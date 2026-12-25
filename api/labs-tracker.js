// Medinn Labs device tracker (/labs/tracker). Private: one admin passcode. Data lives in two private Notion databases.
// Env vars (Vercel): LABS_ADMIN_KEY (20+ characters), LABS_SESSION_SECRET (32+ characters), NOTION_LABS_TOKEN, NOTION_LABS_DEVICES_DB,
// NOTION_LABS_LOG_DB. Sign-in attempts are limited in Redis when it is connected, otherwise in this server's memory.
// GET  /api/labs-tracker            -> { configured, signedIn, devices? }
// GET  /api/labs-tracker?a=log[&id=<device page id>] -> { log }
// POST /api/labs-tracker { a: 'login' | 'logout' | 'device' | 'log', ... }
const crypto = require('crypto');
const INDEX = require('../labs/data/devices.json').devices;
const TYPES = Object.fromEntries(INDEX.map((d) => [d.slug, d]));
const E = process.env;
const RURL = E.KV_REST_API_URL || E.UPSTASH_REDIS_REST_URL, RTOK = E.KV_REST_API_TOKEN || E.UPSTASH_REDIS_REST_TOKEN;
const READY = (E.LABS_ADMIN_KEY || '').length >= 20 && (E.LABS_SESSION_SECRET || '').length >= 32 && !!(E.NOTION_LABS_TOKEN && E.NOTION_LABS_DEVICES_DB && E.NOTION_LABS_LOG_DB);
const NAPI = E.NOTION_API_BASE || 'https://api.notion.com/v1'; // the override exists only for local tests
const COOKIE = 'labs_session', LIFE = 7 * 24 * 3600, TRIES = 8, WINDOW = 900;
const SELECT = {
  source: ['Purchased', 'Donated', 'Unknown'], cover: ['Warranty', 'AMC', 'CMC', 'None', 'Unknown'], status: ['In use', 'Needs attention', 'Out of service', 'Retired'],
  use: ['Daily', 'Weekly', 'Rarely', 'Unknown'], kind: ['Fault', 'Service', 'Calibration', 'Safety check'],
  domain: ['Setup and training', 'Power supply', 'Tubes and leaks', 'Mechanical parts', 'Motors and pumps', 'Electronics'],
};
class Bad extends Error {}

// ---------- session ----------
const key = () => crypto.createHash('sha256').update(E.LABS_SESSION_SECRET + '\n' + E.LABS_ADMIN_KEY).digest(); // changing either one signs everyone out
const sign = (exp) => crypto.createHmac('sha256', key()).update('labs.' + exp).digest('hex');
const digest = (s) => crypto.createHmac('sha256', key()).update(String(s)).digest();
const same = (a, b) => crypto.timingSafeEqual(digest(a), digest(b));
function signedIn(req) {
  const m = /(?:^|;\s*)labs_session=(\d{10})\.([a-f0-9]{64})(?:;|$)/.exec(req.headers.cookie || '');
  return !!m && Number(m[1]) > Date.now() / 1000 && same(m[2], sign(m[1]));
}
const cookie = (v, age) => `${COOKIE}=${v}; Path=/api/labs-tracker; HttpOnly; Secure; SameSite=Strict; Max-Age=${age}`;

// ---------- sign-in limit ----------
const mem = new Map();
async function redis(cmd) {
  const r = await fetch(RURL, { method: 'POST', headers: { Authorization: 'Bearer ' + RTOK, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error('redis ' + r.status);
  return (await r.json()).result;
}
async function tooMany(req) {
  const ip = String((req.headers['x-forwarded-for'] || '').split(',')[0] || 'x').trim();
  const k = 'rl:labs-login:' + crypto.createHash('sha256').update(ip + 'medinn').digest('hex').slice(0, 24);
  if (RURL && RTOK) {
    try {
      const n = Number(await redis(['INCR', k]));
      if (n === 1) await redis(['EXPIRE', k, WINDOW]);
      return n > TRIES;
    } catch (e) { /* fall through to memory */ }
  }
  const now = Date.now(); let r = mem.get(k);
  if (!r || r.until < now) r = { n: 0, until: now + WINDOW * 1000 };
  r.n += 1; mem.set(k, r); if (mem.size > 500) mem.delete(mem.keys().next().value);
  return r.n > TRIES;
}
function sameOrigin(req) {
  const host = req.headers['x-forwarded-host'] || req.headers.host;
  try { return new URL(req.headers.origin).host === host; } catch (e) { return false; }
}

// ---------- input ----------
const text = (v, max) => String(v == null ? '' : v).replace(/\r/g, '').trim().slice(0, max);
const pick = (v, name, fallback) => { const s = text(v, 60); if (!s && fallback !== undefined) return fallback; if (!SELECT[name].includes(s)) throw new Bad('Choose a valid option for ' + name + '.'); return s; };
function date(v, label, need) {
  const s = text(v, 10);
  if (!s) { if (need) throw new Bad('Add ' + label + '.'); return null; }
  const d = new Date(s + 'T00:00:00Z');
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s) || isNaN(d) || d.toISOString().slice(0, 10) !== s || s < '1980-01-01' || s > '2100-01-01') throw new Bad('Check ' + label + '.');
  return s;
}
function number(v, label, min, max) {
  if (v === '' || v == null) return null;
  const n = Number(v); if (!Number.isFinite(n) || n < min || n > max) throw new Bad('Check ' + label + '.');
  return n;
}
const pageId = (v) => { const s = text(v, 40).replace(/-/g, ''); if (!/^[a-f0-9]{32}$/.test(s)) throw new Bad('Unknown device.'); return s; };

// ---------- dates ----------
const today = () => new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10); // India
function addMonths(iso, n) {
  const [y, m, d] = iso.split('-').map(Number), last = new Date(Date.UTC(y, m - 1 + n + 1, 0)).getUTCDate();
  return new Date(Date.UTC(y, m - 1 + n, Math.min(d, last))).toISOString().slice(0, 10);
}
const nextDue = (d) => d.dueOverride || (d.lastChecked && d.perYear ? addMonths(d.lastChecked, Math.round(12 / d.perYear)) : null);

// ---------- Notion ----------
const P = {
  title: (v) => ({ title: [{ type: 'text', text: { content: v } }] }), rt: (v) => ({ rich_text: v ? [{ type: 'text', text: { content: v } }] : [] }),
  sel: (v) => ({ select: v ? { name: v } : null }), date: (v) => ({ date: v ? { start: v } : null }), num: (v) => ({ number: v }),
};
const G = {
  t: (p) => ((p && (p.title || p.rich_text)) || []).map((x) => x.plain_text || (x.text && x.text.content) || '').join(''), s: (p) => (p && p.select && p.select.name) || '',
  d: (p) => (p && p.date && p.date.start && p.date.start.slice(0, 10)) || null, n: (p) => (p && typeof p.number === 'number' ? p.number : null),
};
async function notion(method, path, body) {
  const r = await fetch(NAPI + path, { method, headers: { Authorization: 'Bearer ' + E.NOTION_LABS_TOKEN, 'Notion-Version': '2022-06-28', 'Content-Type': 'application/json' }, body: body && JSON.stringify(body) });
  if (!r.ok) { const err = new Error('notion ' + r.status); err.status = r.status; throw err; }
  return r.json();
}
async function all(db, query) {
  const out = []; let cursor;
  for (let i = 0; i < 20; i++) {
    const j = await notion('POST', `/databases/${db}/query`, { ...query, page_size: 100, ...(cursor ? { start_cursor: cursor } : {}) });
    out.push(...j.results); if (!j.has_more) return { rows: out, more: false }; cursor = j.next_cursor;
  }
  return { rows: out, more: true };
}
function readDevice(p) {
  const q = p.properties, type = G.t(q.Type);
  const d = { id: p.id.replace(/-/g, ''), tag: G.t(q.Tag), type, typeName: TYPES[type] ? TYPES[type].name : type, model: G.t(q['Make and model']), serial: G.t(q.Serial), location: G.t(q.Location), source: G.s(q.Source), cover: G.s(q.Cover),
    coverEnds: G.d(q['Cover ends']), status: G.s(q.Status), use: G.s(q['Use level']), perYear: G.n(q['Checks per year']), lastChecked: G.d(q['Last checked']), dueOverride: G.d(q['Next due override']), notes: G.t(q.Notes) };
  d.nextDue = nextDue(d); d.overdue = d.status !== 'Retired' && !!d.nextDue && d.nextDue < today();
  return d;
}
const readLog = (p) => { const q = p.properties; return { id: p.id.replace(/-/g, ''), deviceId: G.t(q['Device ID']), tag: G.t(q['Device tag']), kind: G.s(q.Kind), date: G.d(q.Date), domain: G.s(q['Fault domain']), details: G.t(q.Details), downStart: G.d(q['Downtime start']), downEnd: G.d(q['Downtime end']), cost: G.n(q['Parts cost']), by: G.t(q['Done by']), certificate: G.t(q.Certificate) }; };
async function ownDevice(id) { // a page id from the browser must belong to our devices database
  const p = await notion('GET', '/pages/' + id).catch((e) => { if (e.status === 404 || e.status === 400) throw new Bad('Unknown device.'); throw e; });
  if (!p.parent || String(p.parent.database_id || '').replace(/-/g, '') !== E.NOTION_LABS_DEVICES_DB.replace(/-/g, '')) throw new Bad('Unknown device.');
  return readDevice(p);
}

async function saveDevice(b) {
  const type = text(b.type, 60), tag = text(b.tag, 40).toUpperCase();
  if (!Object.hasOwn(TYPES, type)) throw new Bad('Choose the type of device.');
  if (!/^[A-Z0-9][A-Z0-9._/-]{1,39}$/.test(tag)) throw new Bad('The tag needs 2 to 40 letters, numbers or dashes, with no spaces.');
  const id = b.id ? pageId(b.id) : null;
  if (id) await ownDevice(id);
  const dup = await notion('POST', `/databases/${E.NOTION_LABS_DEVICES_DB}/query`, { filter: { property: 'Tag', title: { equals: tag } }, page_size: 5 });
  if (dup.results.some((p) => p.id.replace(/-/g, '') !== id)) throw new Bad('That tag is already used.');
  const properties = {
    Tag: P.title(tag), Type: P.rt(type), 'Make and model': P.rt(text(b.model, 120)), Serial: P.rt(text(b.serial, 80)), Location: P.rt(text(b.location, 120)), Source: P.sel(pick(b.source, 'source', 'Unknown')), Cover: P.sel(pick(b.cover, 'cover', 'Unknown')),
    'Cover ends': P.date(date(b.coverEnds, 'the date the cover ends')), Status: P.sel(pick(b.status, 'status', 'In use')), 'Use level': P.sel(pick(b.use, 'use', 'Unknown')),
    'Checks per year': P.num(number(b.perYear, 'the checks a year', 0.2, 12) || TYPES[type].checksPerYear), 'Last checked': P.date(date(b.lastChecked, 'the last check date')), 'Next due override': P.date(date(b.dueOverride, 'the next due date')), Notes: P.rt(text(b.notes, 1500)),
  };
  return readDevice(id ? await notion('PATCH', '/pages/' + id, { properties }) : await notion('POST', '/pages', { parent: { database_id: E.NOTION_LABS_DEVICES_DB }, properties }));
}
async function saveLog(b) {
  const id = pageId(b.deviceId), kind = pick(b.kind, 'kind'), on = date(b.date, 'the date', true), details = text(b.details, 1800);
  const downStart = date(b.downStart, 'when it stopped working'), downEnd = date(b.downEnd, 'when it was working again');
  if (on > today()) throw new Bad('The date cannot be in the future.');
  if (downEnd && !downStart) throw new Bad('Add when it stopped working.');
  if (downEnd && downEnd < downStart) throw new Bad('It cannot be working again before it stopped.');
  if (!details) throw new Bad('Say what happened.');
  const domain = kind === 'Fault' ? pick(b.domain, 'domain') : '', status = pick(b.status, 'status'), cost = number(b.cost, 'the parts cost', 0, 1e8);
  const dev = await ownDevice(id);
  await notion('POST', '/pages', { parent: { database_id: E.NOTION_LABS_LOG_DB }, properties: {
    Entry: P.title(`${dev.tag}: ${kind}, ${on}`), 'Device tag': P.rt(dev.tag), 'Device ID': P.rt(id), Kind: P.sel(kind), Date: P.date(on), 'Fault domain': P.sel(domain), Details: P.rt(details),
    'Downtime start': P.date(downStart), 'Downtime end': P.date(downEnd), 'Parts cost': P.num(cost), 'Done by': P.rt(text(b.by, 120)), Certificate: P.rt(text(b.certificate, 120)) } });
  const up = { Status: P.sel(status) };
  if ((kind === 'Calibration' || kind === 'Safety check') && (!dev.lastChecked || on >= dev.lastChecked)) { up['Last checked'] = P.date(on); up['Next due override'] = P.date(null); }
  try { return { device: readDevice(await notion('PATCH', '/pages/' + id, { properties: up })) }; }
  catch (e) { console.error('labs-tracker update after log', e.message); return { device: dev, warning: 'The entry was saved, but the device status and due date were not updated. Edit the device to correct them.' }; }
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  if (!READY) return res.status(503).json({ configured: false });
  const inside = signedIn(req);
  try {
    if (req.method === 'GET') {
      const a = (req.query && req.query.a) || '';
      if (!inside) return a ? res.status(401).json({ error: 'Sign in first.' }) : res.status(200).json({ configured: true, signedIn: false });
      if (a === 'log') {
        const q = { sorts: [{ property: 'Date', direction: 'descending' }] };
        if (req.query.id) q.filter = { property: 'Device ID', rich_text: { equals: pageId(req.query.id) } };
        const { rows, more } = await all(E.NOTION_LABS_LOG_DB, q);
        return res.status(200).json({ log: rows.map(readLog), more });
      }
      const { rows, more } = await all(E.NOTION_LABS_DEVICES_DB, {});
      return res.status(200).json({ configured: true, signedIn: true, today: today(), devices: rows.map(readDevice), more });
    }
    if (req.method !== 'POST') { res.setHeader('Allow', 'GET, POST'); return res.status(405).json({ error: 'Method not allowed.' }); }
    if (!sameOrigin(req) || !/^application\/json/i.test(req.headers['content-type'] || '')) return res.status(403).json({ error: 'This request did not come from the tracker page.' });
    let b; try { b = req.body; if (typeof b === 'string') b = JSON.parse(b); } catch (e) { b = null; }
    if (!b || typeof b !== 'object') return res.status(400).json({ error: 'Bad request.' });
    if (b.a === 'login') {
      if (await tooMany(req)) return res.status(429).json({ error: 'Too many attempts. Try again in 15 minutes.' });
      if (typeof b.key !== 'string' || b.key.length > 300 || !same(b.key, E.LABS_ADMIN_KEY)) return res.status(401).json({ error: 'That passcode is not right.' });
      const exp = Math.floor(Date.now() / 1000) + LIFE;
      res.setHeader('Set-Cookie', cookie(exp + '.' + sign(exp), LIFE));
      return res.status(200).json({ ok: true });
    }
    if (b.a === 'logout') { res.setHeader('Set-Cookie', cookie('', 0)); return res.status(200).json({ ok: true }); }
    if (!inside) return res.status(401).json({ error: 'Sign in first.' });
    if (b.a === 'device') return res.status(200).json({ ok: true, device: await saveDevice(b) });
    if (b.a === 'log') return res.status(200).json({ ok: true, ...(await saveLog(b)) });
    return res.status(400).json({ error: 'Bad request.' });
  } catch (e) {
    if (e instanceof Bad) return res.status(400).json({ error: e.message });
    console.error('labs-tracker', e.message);
    return res.status(502).json({ error: 'Notion did not answer as expected. If you were saving, check the list before you try again.' });
  }
};
