/* Medinn Labs: the device and evidence filters, and the calibration cost worksheet. Pages work without it. */
(() => {
  const $ = (id) => document.getElementById(id);
  const nav = document.querySelector('.lnav .wrap'), cur = nav && nav.querySelector('[aria-current]');
  if (cur && cur.offsetLeft + cur.offsetWidth > nav.clientWidth) nav.scrollLeft = cur.offsetLeft - 20;
  const list = $('list'), q = $('q');
  if (list && q) {
    const items = [...list.children], chips = [...document.querySelectorAll('.chip')];
    const sel = { t: $('f-t'), d: $('f-d'), r: $('f-r') };
    const noun = sel.t ? 'source' : 'device';
    let group = '';
    const P = new URLSearchParams(location.search);
    if (P.get('q')) q.value = P.get('q').slice(0, 80);
    if (sel.d && P.get('device') && [...sel.d.options].some((o) => o.value === P.get('device'))) sel.d.value = P.get('device');
    const run = () => {
      const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
      let n = 0;
      for (const li of items) {
        const d = li.dataset;
        const ok = words.every((w) => d.q.includes(w)) && (!group || d.g === group)
          && (!sel.t || ((!sel.t.value || d.t === sel.t.value) && (!sel.r.value || d.r === sel.r.value) && (!sel.d.value || d.d === '*' || d.d.split(' ').includes(sel.d.value))));
        li.hidden = !ok; if (ok) n++;
      }
      $('count').textContent = n + ' ' + noun + (n === 1 ? '' : 's');
      $('none').hidden = n > 0;
    };
    q.addEventListener('input', run);
    Object.values(sel).forEach((s) => s && s.addEventListener('change', run));
    chips.forEach((c) => c.addEventListener('click', () => { group = c.dataset.g; chips.forEach((x) => x.setAttribute('aria-pressed', String(x === c))); run(); }));
    run();
  }

  const f = $('calc');
  if (f) {
    const inr = (n) => '₹' + Math.round(n).toLocaleString('en-IN');
    const num = (id) => { const v = $(id).value.trim(); return v === '' || !(Number(v) >= 0) ? null : Number(v); };
    const run = () => {
      const n = num('c-n'), per = num('c-per'), price = num('c-price'), tool = num('c-tool'), cal = num('c-toolcal') || 0;
      const out = $('c-out');
      if (!n || !per || !price) { out.textContent = 'Enter a quoted price to see the yearly cost.'; return; }
      const year = n * per * price;
      let t = (n * per).toLocaleString('en-IN') + ' checks a year. Paying for each one: ' + inr(year) + ' a year.';
      if (tool) {
        const save = year - cal;
        t += save > 0 ? '\nThe tester costs as much as ' + (tool / save).toFixed(1) + ' years of paid checks, after its own calibration.' : '\nCalibrating the tester would cost more than paying for each check.';
      }
      out.textContent = t;
    };
    const dev = () => { $('c-per').value = $('c-dev').value; run(); };
    $('c-dev').addEventListener('change', dev);
    f.addEventListener('input', run);
    f.addEventListener('submit', (e) => e.preventDefault());
    dev();
  }
})();
