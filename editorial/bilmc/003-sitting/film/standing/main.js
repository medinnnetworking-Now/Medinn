// main.js — STANDING: story → timeline (from the voice durations) → frames, subtitles and sound events
import { W, H, FB, C, T, LUT, makeOut, mosaic, darken, whiten, bayer, bayer8, clamp, ss, eio, eo } from './px.js';
import { DRAW, overworld, NODES } from './scenes.js';
import { dialog, paginate, portrait, win } from './ui.js';
import { loadFootage } from './footage.js';
import { text, textW } from './font.js';

const q = new URLSearchParams(location.search), NOSUB = q.has('nosub');
const LINES = await (await fetch('./lines.json')).json(), VD = await (await fetch('./voices/dur.json')).json();
const LINE = Object.fromEntries(LINES.map(l => [l.id, l]));
const fb = new FB(), out = makeOut(document.getElementById('c'));

// ———— story ————
const SCENES = [
  { id: 'title', mood: 'title', lines: ['01', '02', { id: 'name', dur: 7, msg: 'A NAME HAS TO END IN "SIR".', skin: 'crit' }] },
  { id: 'ward', mood: 'drone', lines: ['03', '04', '05', '06'] },
  { id: 'corridor', mood: 'tense', lines: ['07', '08', '09', '10', { id: 'x10', dur: 1.5 }] },
  { id: 'logbook', mood: 'sad', lines: ['11', '12', '13'] },
  { id: 'roster', mood: 'sad', lines: ['14', '15', '16', { id: 'x16', dur: 1 }] },
  { id: 'class', mood: 'class', lines: ['17', '18', '19', '20'] },
  { id: 'gate', mood: 'boss', lines: ['21', '22', '22b', '23', '24', '25', '26', { id: 'x26', dur: 4.5 }] },
  { id: 'cave', mood: 'cave', lines: ['27', '28', '29', '30', '31'] },
  { id: 'fear', mood: 'sparse', lines: ['32', '33', '34', { id: 'x34', dur: 1 }] },
  { id: 'bedside', mood: 'warm', lines: ['35', '36', '37', '38', { id: 'x38', dur: 1 }] },
  { id: 'induct', mood: 'full', lines: ['39', '40', '41', '42', { id: 'x42', dur: 4 }] },
  { id: 'limit', mood: 'march', lines: ['43', '44', { id: 'x44', dur: 2 }] },
  { id: 'save', mood: 'save', lines: ['45', '46', { id: 'x46', dur: 6.5 }] },
];
const SKIN = { '09': 'ink', '10': 'crit', '11': 'crit', '12': 'crit', '13': 'crit', '14': 'crit', '15': 'crit', '16': 'crit', '17': 'crit', '18': 'crit', '19': 'crit', '20': 'ink', '21': 'author', '22': 'crit', '22b': 'crit', '23': 'crit', '24': 'ink', '25': 'crit', '26': 'ink', '29': 'crit', '30': 'ev', '33': 'crit', '34': 'ink', '37': 'ev', '38': 'ink', '40': 'ev', '41': 'ink', '42': 'ink', '43': 'crit', '44': 'ink', '45': 'ink' };
const MOOD = { '03': 'neutral', '04': 'neutral', '12': 'sad', '13': 'sad', '15': 'sad', '16': 'flat', '17': 'sad', '18': 'sad', '19': 'tear', '20': 'flat', '25': 'flat', '26': 'flat', '38': 'hope', '39': 'hope', '41': 'hope', '42': 'hope', '45': 'hope', '46': 'hope' };
const PRE = { '19': 1.4, '20': .9, '22b': .15, '23': .3, '26': 1.2, '37': .3, '42': .3 };
const GAP = .55, LEAD = .9, TAIL = .9, HOP = 3.4;

// ———— timeline ————
const SEG = []; let clock = 0;
SCENES.forEach((S, i) => {
  if (i > 0) { SEG.push({ type: 'hop', t0: clock, t1: clock + HOP, from: i - 1, to: i }); clock += HOP; }
  const L = {}; let c = LEAD;
  for (const ln of S.lines) {
    const id = typeof ln === 'string' ? ln : ln.id, dur = typeof ln === 'string' ? VD[id] : ln.dur;
    c += (PRE[id] || 0) + (typeof ln === 'string' && c > LEAD ? GAP : 0); if (typeof ln !== 'string' && c > LEAD) c += 0;
    L[id] = { a: c, b: c + dur, dur, voice: typeof ln === 'string', msg: typeof ln === 'string' ? null : ln.msg, skin: typeof ln === 'string' ? (SKIN[id] || 'author') : (ln.skin || 'author') };
    c += dur;
  }
  const dur = c + TAIL; SEG.push({ type: 'scene', S, i, t0: clock, t1: clock + dur, dur, L }); clock += dur;
});
const DUR = clock + .4; window.DUR = DUR;

// ———— Malayalam line, drawn into pixels (the pixel font has no Malayalam) ————
await new FontFace('NotoML', 'url(./noto-sans-malayalam.ttf)').load().then(f => document.fonts.add(f));
function mlBitmap(col, w = 232) {
  const rows = [LINE['22b'].ml.split('? ')[0] + '?', LINE['22b'].ml.split('? ')[1]];
  const c = document.createElement('canvas'); c.width = w; c.height = 26; const g = c.getContext('2d'); g.font = '11px NotoML, sans-serif'; g.textBaseline = 'top'; g.fillStyle = '#000';
  rows.forEach((r, i) => g.fillText(r, 0, i * 13 - 1));
  const d = g.getImageData(0, 0, w, 26).data, o = { w, h: 26, d: new Uint8Array(w * 26).fill(T) };
  for (let i = 0; i < w * 26; i++) if (d[i * 4 + 3] > 120) o.d[i] = col;
  return o;
}
const ML_INK = mlBitmap(C.ink), ML_WHITE = mlBitmap(C.white);

// ———— sound events + subtitles ————
const EV = [], SUBS = [], ev = (t, type, o = {}) => EV.push({ t: +t.toFixed(3), type, ...o });
for (const s of SEG) {
  if (s.type === 'hop') { ev(s.t0, 'mood', { name: 'road' }); for (let k = s.t0 + .5; k < s.t1 - 1.0; k += .25) ev(k, 'step'); ev(s.t1 - .9, 'swirl'); continue; }
  const { S, L } = s, t0 = s.t0; ev(t0, 'mood', { name: S.mood }); ev(t0 + .02, 'mosaic');
  for (const [id, l] of Object.entries(L)) {
    if (l.voice) ev(t0 + l.a, 'vo', { id });
    const txt = l.voice ? LINE[id].sub : l.msg;
    if (txt && !(LINE[id] && LINE[id].ml)) { const n = txt.length, ty = Math.max(.5, l.dur * .92), kind = SKIN[id] === 'crit' || l.skin === 'crit' ? 'blipC' : 'blip'; for (let i = 0; i < n; i += 2) if (txt[i] !== ' ') ev(t0 + l.a + i / n * ty, kind); }
    if (txt) SUBS.push({ t0: t0 + l.a, t1: t0 + l.b + .45, text: txt });
  }
  const A = id => t0 + L[id].a;
  if (S.id === 'title') { ev(A('name') + 1.4, 'sirforce'); ev(A('name') + 1.9, 'sirforce'); ev(A('name') + 2.4, 'sirforce'); ev(A('name') + 3.6, 'deny'); }
  if (S.id === 'ward') { for (let k = A('04') + 1.4; k < A('04') + 1.4 + .1; k += 1) ev(k, 'flashin'); }
  if (S.id === 'corridor') { ev(A('07') + .5, 'door'); ev(A('07') + 1.2, 'alert'); }
  if (S.id === 'logbook') { ev(A('12'), 'ring'); }
  if (S.id === 'roster') { ev(A('15'), 'hit'); ev(A('15') + 1.6, 'hit'); }
  if (S.id === 'class') { for (let k = A('17') + 1.5; k < A('19') + .2; k += .45) ev(k, 'laugh'); ev(A('19') + .2, 'collapse'); ev(A('19') + .5, 'collapse', { k: 1 }); }
  if (S.id === 'gate') { ev(A('25') + .6, 'hit'); ev(A('26') + 1.6, 'cursor'); ev(A('26') + 2.6, 'cursor'); ev(A('26') + 3.4, 'select'); ev(A('26') + 4.0, 'crit'); }
  if (S.id === 'cave') { ev(A('31') + 0, 'cursor'); for (let k = 1; k < 8; k++) ev(A('31') + k * .83, 'cursor'); }
  if (S.id === 'fear') { ev(A('33') + 1.5, 'swell'); }
  if (S.id === 'bedside') { ev(A('37') + .3, 'fanfare'); ev(A('37') + 2.6, 'flood'); }
  if (S.id === 'induct') { for (let i = 0; i < 6; i++) ev(A('39') + .3 + i * .5, 'select'); ev(A('42') + .4, 'flood'); }
  if (S.id === 'limit') { for (let i = 0; i < 5; i++) ev(A('44') + 1.2 + i * 1.7, 'unlock'); }
  if (S.id === 'save') { ev(A('46') + 1.2, 'sit'); ev(A('46') + 3.0, 'savedone'); }
}
EV.sort((a, b) => a.t - b.t);
window.EV = EV; window.SUBS = SUBS;
window.TEXTS = () => [];

await loadFootage();

// ———— effects ————
function swirl(u32, amt) {
  const s = u32.slice(), cx = W / 2, cy = H / 2, R = Math.hypot(cx, cy);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const dx = x - cx, dy = y - cy, r = Math.hypot(dx, dy), a = Math.atan2(dy, dx) + amt * 5 * (1 - r / R);
    const sx = Math.round(cx + Math.cos(a) * r), sy = Math.round(cy + Math.sin(a) * r);
    u32[y * W + x] = sx < 0 || sy < 0 || sx >= W || sy >= H ? 0xffffffff : s[sy * W + sx];
  }
  if (amt > .55) { const k = (amt - .55) / .45; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (bayer8(x, y) < k) u32[y * W + x] = 0xffffffff; }
}
function shake(u32, dx, dy) { const s = u32.slice(); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const X = x - dx, Y = y - dy; u32[y * W + x] = X < 0 || Y < 0 || X >= W || Y >= H ? 0xff000000 : s[Y * W + X]; } }
function applyRegions(regs) { for (const r of regs) for (let y = Math.max(0, r.y); y < Math.min(H, r.y + r.h); y++) for (let x = Math.max(0, r.x); x < Math.min(W, r.x + r.w); x++) { const i = y * W + x; out.u32[i] = r.lut[fb.d[i]]; } }

// ———— dialog for the active line ————
function drawDialog(seg, t) {
  if (NOSUB) return;
  const ids = Object.keys(seg.L), lt = t - seg.t0;
  for (let k = 0; k < ids.length; k++) {
    const id = ids[k], l = seg.L[id], nxt = seg.L[ids[k + 1]], end = Math.min(l.b + .45, nxt ? nxt.a - .02 : 1e9);
    if (lt < l.a - .03 || lt >= end) continue;
    const txt = l.voice ? LINE[id].sub : l.msg; if (!txt) return;
    const kind = id === '22b' ? 'jr' : 'hero', mood = MOOD[id] || 'neutral', skin = l.skin;
    if (id === '22b') { dialog(fb, { skin, portrait: portrait('jr'), pages: [['']], t: 0, dur: 1 }); fb.blit(ML_WHITE, 56, 137); return; }
    dialog(fb, { skin, portrait: l.voice ? portrait(kind, mood, lt) : portrait('senior'), pages: paginate(txt, true), t: lt - l.a, dur: l.dur });
    return;
  }
}

// ———— render ————
window.render = function (t) {
  t = clamp(t, 0, DUR - .01);
  const seg = SEG.find(s => t >= s.t0 && t < s.t1) || SEG[SEG.length - 1];
  fb.clear(C.ink);
  let r;
  if (seg.type === 'hop') { r = overworld(fb, { t: t - seg.t0 }, seg.from - 1, seg.to - 1, HOP); }
  else {
    const st = { t: t - seg.t0, L: seg.L, dur: seg.dur, ml: ML_INK };
    r = DRAW[seg.S.id](fb, st); drawDialog(seg, t);
    const intro = st.t < .45 ? Math.round(10 * (1 - st.t / .45)) + 1 : 1; r.mos = Math.max(r.mos || 1, intro);
    if (seg.S.id === 'save' && st.t < .45) r.lut = darken(r.lut, 0);
  }
  out.present(fb, r.lut, r.lutB || null, r.pick || null);
  if (r.regions) applyRegions(r.regions);
  if (r.swirl) swirl(out.u32, r.swirl);
  if (r.mos && r.mos > 1) mosaic(out.u32, r.mos);
  if (r.shake) shake(out.u32, r.shake[0], r.shake[1]);
  out.post(() => {}); out.show();
};
window.READY = true;
// the render tools drive render(t) themselves; the playable page (index.html?play=1) runs its own clock with the voice
if (q.has('play') || window.__PLAY) import('./play.js');
if (q.has('t')) window.render(+q.get('t'));
