/* Medinn Labs private tracker. Everything from the server is written with textContent, never as HTML. */
(() => {
  const app = document.getElementById('app'), API = '/api/labs-tracker';
  let S = { devices: [], today: '' }, filter = 'all', types = null;
  const el = (t, props, ...kids) => { const n = document.createElement(t); for (const [k, v] of Object.entries(props || {})) { if (v == null || v === false) continue; if (k === 'on') n.addEventListener(v[0], v[1]); else if (k in n && k !== 'list' && k !== 'form') n[k] = v; else n.setAttribute(k, v); } n.append(...kids.flat().filter((x) => x != null && x !== false)); return n; };
  const show = (...n) => { app.textContent = ''; app.append(...n.filter(Boolean)); scrollTo(0, 0); };
  const btn = (txt, fn, ghost) => el('button', { type: 'button', className: 'btn' + (ghost ? ' ghost' : ''), on: ['click', fn] }, txt);
  const nice = (iso) => (iso ? new Date(iso + 'T00:00:00').toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) : 'Not set');
  async function call(body, query) {
    try {
      const r = await fetch(API + (query || ''), body ? { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) } : {});
      const j = await r.json(); j.status = r.status;
      if (r.status === 401 && !(body && body.a === 'login')) { login('Your session ended. Sign in again.'); j.gone = true; }
      return j;
    } catch (e) { return { error: 'No connection. Nothing was saved.', status: 0 }; }
  }
  async function start() {
    const j = await call();
    if (j.configured === false) return show(el('p', { className: 'rev' }, el('b', {}, 'The tracker is not set up yet. '), 'Add the five settings listed in editorial/labs/HANDOFF.md in Vercel, then redeploy.'));
    if (j.error) return show(el('p', { className: 'stop' }, j.error), btn('Try again', start, true));
    if (!j.signedIn) return login();
    S = j;
    if (!types) types = await fetch('/labs/data/devices.json').then((r) => r.json()).then((d) => d.devices.map((x) => [x.slug, x.name, x.checksPerYear]).sort((a, b) => a[1].localeCompare(b[1])));
    const tag = new URLSearchParams(location.search).get('d'), hit = tag && S.devices.find((d) => d.tag === tag.toUpperCase());
    if (tag) history.replaceState(null, '', location.pathname);
    if (hit) device(hit); else list(tag && 'No device has the tag ' + tag.slice(0, 40) + '.');
  }
  function login(msg) {
    const key = el('input', { type: 'password', autocomplete: 'current-password', required: true }), err = el('p', { className: 'err full', role: 'alert' }, msg || '');
    show(el('form', { className: 'tf', on: ['submit', async (e) => { e.preventDefault(); err.textContent = 'Signing in'; const j = await call({ a: 'login', key: key.value }); if (j.error) { err.textContent = j.error; key.select(); } else start(); }] },
      el('label', { className: 'full' }, 'Passcode', key), err, el('div', { className: 'full' }, el('button', { className: 'btn' }, 'Sign in'))));
    key.focus();
  }

  const F = { all: ['All', (d) => d.status !== 'Retired'], over: ['Overdue', (d) => d.overdue], att: ['Needs attention', (d) => d.status === 'Needs attention' || d.status === 'Out of service'], nodate: ['No check date', (d) => !d.nextDue && d.status !== 'Retired'], ret: ['Retired', (d) => d.status === 'Retired'] };
  function list(msg) {
    const rows = S.devices.filter(F[filter][1]).sort((a, b) => (a.nextDue || '9') < (b.nextDue || '9') ? -1 : 1);
    show(msg && el('p', { className: 'rev', role: 'status' }, msg), S.more && el('p', { className: 'stop' }, 'Only the first 2,000 devices are shown.'),
      el('div', { className: 'tb' }, btn('Add a device', () => edit()), btn('Export devices', exportDevices, true), btn('Export service log', exportLog, true), btn('Sign out', async () => { await call({ a: 'logout' }); login('Signed out.'); }, true)),
      el('div', { className: 'sum', role: 'group', 'aria-label': 'Show' }, Object.entries(F).map(([k, [name, fn]]) => el('button', { type: 'button', className: 'chip', 'aria-pressed': String(k === filter), on: ['click', () => { filter = k; list(); }] }, name + ' ' + S.devices.filter(fn).length))),
      rows.length ? el('ul', { className: 'tl2' }, rows.map((d) => el('li', {}, el('button', { type: 'button', on: ['click', () => device(d)] }, el('b', {}, d.tag + '  ' + d.typeName), el('span', {}, [d.model, d.location, d.status].filter(Boolean).join(' · ')), el('span', { className: 'due' + (d.overdue ? ' over' : '') }, d.nextDue ? (d.overdue ? 'Overdue since ' : 'Due ') + nice(d.nextDue) : 'No date')))))
        : el('p', { className: 'none' }, S.devices.length ? 'Nothing here.' : 'No devices yet. Add the first one to start.'),
      el('p', { className: 'note' }, 'Never enter patient names, numbers or any other patient details.'));
  }

  function field(name, label, v, o) {
    o = o || {}; let c;
    if (o.opts) c = el('select', { name, required: !!o.req }, o.req && !v ? el('option', { value: '' }, 'Choose') : null, o.opts.map((x) => { const [val, txt] = Array.isArray(x) ? x : [x, x]; return el('option', { value: val, selected: val === v }, txt); }));
    else if (o.area) c = el('textarea', { name, rows: 3, maxLength: o.max || 1500, required: !!o.req, value: v || '' });
    else c = el('input', { name, type: o.type || 'text', value: v == null ? '' : v, required: !!o.req, maxLength: o.type ? undefined : o.max || 120, min: o.min, max: o.maxv, step: o.step, autocomplete: 'off' });
    return el('label', { className: o.full ? 'full' : '' }, label, c);
  }
  function form(title, fields, save, back) {
    const err = el('p', { className: 'err full', role: 'alert' }), go = el('button', { className: 'btn' }, 'Save');
    show(el('h2', {}, title), el('form', { className: 'tf', on: ['submit', async (e) => { e.preventDefault(); if (go.disabled) return; go.disabled = true; err.textContent = 'Saving'; const j = await save(Object.fromEntries(new FormData(e.target))); go.disabled = false; if (j && j.error && !j.gone) err.textContent = j.error; }] }, fields, err, el('div', { className: 'full tb' }, go, btn('Cancel', back, true))));
  }
  const put = (d) => { const i = S.devices.findIndex((x) => x.id === d.id); if (i < 0) S.devices.push(d); else S.devices[i] = d; };
  function edit(d) {
    const v = d || { status: 'In use', source: 'Unknown', cover: 'Unknown', use: 'Unknown' };
    form(d ? 'Edit ' + d.tag : 'Add a device', [
      field('type', 'Type of device', v.type, { opts: types.map((t) => [t[0], t[1]]), req: true }), field('tag', 'Tag, such as ICU-VENT-01', v.tag, { req: true, max: 40 }), field('model', 'Make and model', v.model), field('serial', 'Serial number', v.serial, { max: 80 }), field('location', 'Location', v.location),
      field('status', 'Status', v.status, { opts: ['In use', 'Needs attention', 'Out of service', 'Retired'] }), field('source', 'How it came', v.source, { opts: ['Purchased', 'Donated', 'Unknown'] }), field('use', 'How often it is used', v.use, { opts: ['Daily', 'Weekly', 'Rarely', 'Unknown'] }),
      field('cover', 'Service cover', v.cover, { opts: ['Warranty', 'AMC', 'CMC', 'None', 'Unknown'] }), field('coverEnds', 'Cover ends', v.coverEnds, { type: 'date' }), field('lastChecked', 'Last calibrated or checked', v.lastChecked, { type: 'date' }),
      field('perYear', 'Checks a year (blank uses the index)', v.perYear, { type: 'number', min: 0.2, maxv: 12, step: 'any' }), field('dueOverride', 'Set the next due date yourself (optional)', v.dueOverride, { type: 'date' }), field('notes', 'Notes. No patient details', v.notes, { area: true, full: true }),
    ], async (b) => { const j = await call({ a: 'device', id: d && d.id, ...b }); if (!j.error) { put(j.device); device(j.device, 'Saved.'); } return j; }, () => (d ? device(d) : list()));
  }
  function log(d) {
    form('New entry for ' + d.tag, [
      field('kind', 'What was done', '', { opts: ['Fault', 'Service', 'Calibration', 'Safety check'], req: true }), field('date', 'Date', S.today, { type: 'date', req: true, maxv: S.today }),
      field('domain', 'Kind of fault (faults only)', '', { opts: [['', 'Not a fault'], 'Setup and training', 'Power supply', 'Tubes and leaks', 'Mechanical parts', 'Motors and pumps', 'Electronics'] }), field('status', 'Status now', d.status, { opts: ['In use', 'Needs attention', 'Out of service', 'Retired'] }),
      field('details', 'What happened. No patient details', '', { area: true, full: true, req: true, max: 1800 }), field('downStart', 'Stopped working on', '', { type: 'date' }), field('downEnd', 'Working again on', '', { type: 'date' }),
      field('cost', 'Parts cost (₹)', '', { type: 'number', min: 0, step: 'any' }), field('by', 'Done by', ''), field('certificate', 'Certificate number', ''),
    ], async (b) => { const j = await call({ a: 'log', deviceId: d.id, ...b }); if (!j.error) { put(j.device); device(j.device, j.warning || 'Entry saved.'); } return j; }, () => device(d));
  }
  function label(d) {
    const q = window.qrcode(0, 'M'); q.addData(location.origin + '/labs/tracker?d=' + encodeURIComponent(d.tag)); q.make();
    const n = q.getModuleCount(), m = 4, NS = 'http://www.w3.org/2000/svg', svg = document.createElementNS(NS, 'svg'), path = document.createElementNS(NS, 'path');
    let p = ''; for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) if (q.isDark(r, c)) p += `M${c + m} ${r + m}h1v1h-1z`;
    svg.setAttribute('viewBox', `0 0 ${n + 2 * m} ${n + 2 * m}`); svg.setAttribute('shape-rendering', 'crispEdges'); svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', 'QR code for ' + d.tag); path.setAttribute('d', p); svg.append(path);
    return el('div', { className: 'label' }, svg, el('div', {}, el('b', {}, d.tag), el('span', {}, d.typeName), el('span', {}, 'Scan for the service record')));
  }
  function printLabel(d) {
    const s = el('div', { className: 'pl-sheet' }, label(d)); document.body.append(s); document.body.classList.add('print-label');
    const done = () => { s.remove(); document.body.classList.remove('print-label'); removeEventListener('afterprint', done); };
    addEventListener('afterprint', done); print();
  }
  async function device(d, msg) {
    const hist = el('div', {}, el('p', { className: 'note' }, 'Loading the service history.')), kv = (k, v) => [el('dt', {}, k), el('dd', {}, v || 'Not recorded')];
    show(btn('All devices', () => list(), true), msg && el('p', { className: 'rev', role: 'status' }, msg), el('h2', { style: 'margin-top:20px' }, d.tag), el('p', { className: 'mut' }, d.typeName + (d.model ? ', ' + d.model : '')),
      d.overdue && el('p', { className: 'stop' }, el('b', {}, 'Check overdue'), 'It was due on ' + nice(d.nextDue) + '.'),
      el('div', { className: 'tb td' }, btn('Log a fault or check', () => log(d)), btn('Edit', () => edit(d), true), btn('Print label', () => printLabel(d), true)),
      el('dl', { className: 'kv' }, kv('Status', d.status), kv('Location', d.location), kv('Next check due', nice(d.nextDue)), kv('Last checked', nice(d.lastChecked)), kv('Checks a year', String(d.perYear || '')), kv('Serial number', d.serial), kv('How it came', d.source), kv('Service cover', d.cover + (d.coverEnds ? ', ends ' + nice(d.coverEnds) : '')), kv('Used', d.use), kv('Notes', d.notes)),
      label(d), el('p', { style: 'margin-top:20px' }, el('a', { className: 'lnk', href: '/labs/devices/' + d.type }, 'Faults and care for this type')), el('h2', { style: 'margin-top:36px' }, 'Service history'), hist);
    const j = await call(null, '?a=log&id=' + d.id); if (j.gone) return; hist.textContent = '';
    if (j.error) return hist.append(el('p', { className: 'stop' }, j.error));
    if (!j.log.length) return hist.append(el('p', { className: 'note' }, 'No entries yet.'));
    hist.append(el('ul', { className: 'elist' }, j.log.map((x) => el('li', {}, el('p', { className: 'st' }, x.kind + ', ' + nice(x.date) + (x.domain ? ', ' + x.domain : '')), el('p', {}, x.details), el('p', { className: 'meta' }, [x.downStart && 'Stopped ' + nice(x.downStart) + (x.downEnd ? ', working again ' + nice(x.downEnd) : ', not yet working'), x.cost != null && 'Parts ₹' + x.cost.toLocaleString('en-IN'), x.by && 'By ' + x.by, x.certificate && 'Certificate ' + x.certificate].filter(Boolean).join(' · '))))));
  }

  const cell = (v) => { let s = v == null ? '' : String(v); if (/^[=+\-@\t]/.test(s) && typeof v !== 'number') s = "'" + s; return /[",\n]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s; }; // a leading ' stops spreadsheets running it as a formula
  function save(name, cols, rows) {
    const csv = '\ufeff' + [cols.map((c) => c[1]), ...rows.map((r) => cols.map((c) => r[c[0]]))].map((r) => r.map(cell).join(',')).join('\r\n');
    const a = el('a', { href: URL.createObjectURL(new Blob([csv], { type: 'text/csv;charset=utf-8' })), download: name + '-' + S.today + '.csv' }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  const exportDevices = () => save('medinn-devices', [['tag', 'Tag'], ['typeName', 'Type'], ['model', 'Make and model'], ['serial', 'Serial'], ['location', 'Location'], ['status', 'Status'], ['source', 'Source'], ['use', 'Use level'], ['cover', 'Cover'], ['coverEnds', 'Cover ends'], ['perYear', 'Checks per year'], ['lastChecked', 'Last checked'], ['nextDue', 'Next due'], ['notes', 'Notes']], S.devices);
  async function exportLog() {
    const j = await call(null, '?a=log'); if (j.gone) return; if (j.error) return list(j.error);
    save('medinn-service-log', [['tag', 'Tag'], ['kind', 'Kind'], ['date', 'Date'], ['domain', 'Fault domain'], ['details', 'Details'], ['downStart', 'Downtime start'], ['downEnd', 'Downtime end'], ['cost', 'Parts cost (INR)'], ['by', 'Done by'], ['certificate', 'Certificate']], j.log);
    if (j.more) list('Only the latest 2,000 entries were exported.');
  }
  start();
})();
