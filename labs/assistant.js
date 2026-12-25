/* Medinn Labs fault assistant page. All answer text is written with textContent, never as HTML. */
(() => {
  const $ = (id) => document.getElementById(id), off = $('as-off'), form = $('as-form'), out = $('as-out'), q = $('as-q'), go = $('as-go'), dev = $('as-dev');
  const el = (t, txt, cls) => { const n = document.createElement(t); if (txt) n.textContent = txt; if (cls) n.className = cls; return n; };
  const want = new URLSearchParams(location.search).get('device');
  if (want && [...dev.options].some((o) => o.value === want)) dev.value = want;
  const link = (href, txt) => { const a = el('a', txt); a.href = href; return a; };
  const notYet = () => {
    off.textContent = ''; off.append(el('b', 'The assistant is not switched on yet. '), 'Until then, the device pages list the same faults, checks and sources. ');
    off.append(link(want && dev.value ? '/labs/devices/' + dev.value : '/labs/devices', want && dev.value ? 'Open the page for this device' : 'Browse the devices'));
  };
  fetch('/api/labs-assistant').then((r) => r.json()).then((j) => { if (j.configured) { off.hidden = true; form.hidden = false; } else notYet(); }).catch(notYet);
  q.addEventListener('input', () => { $('as-n').textContent = q.value.length; });

  form.addEventListener('submit', async (e) => {
    e.preventDefault(); if (go.disabled) return;
    go.disabled = true; const label = go.textContent; go.textContent = 'Checking the device page'; out.textContent = ''; out.append(el('p', 'This can take up to a minute.', 'note'));
    let j;
    try {
      const r = await fetch('/api/labs-assistant', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ device: dev.value, question: q.value, website: $('as-web').value }) });
      j = await r.json();
    } catch (err) { j = { error: 'No connection. Check your internet and try again.' }; }
    go.disabled = false; go.textContent = label; out.textContent = '';
    if (j.error) { out.append(el('p', j.error)); return; }
    out.append(el('h2', { answered: 'What to check', not_covered: 'Not covered by our page', refused: 'Not something this can help with' }[j.outcome] || 'Answer'), el('p', j.summary));
    if (j.checks.length) {
      const ol = el('ol');
      j.checks.forEach((c) => {
        const li = el('li'), src = el('p', 'Source: ', 'lim'); li.append(el('b', c.cause), el('p', c.check));
        c.sources.forEach((s, i) => { if (i) src.append('; '); src.append(link(s.url, s.title)); });
        li.append(src); ol.append(li);
      });
      out.append(ol);
    }
    const stop = el('p', '', 'stop'); stop.append(el('b', 'When to stop'), j.stop); out.append(stop);
    const p = el('p', 'Written by AI from our '); p.append(link(j.page, j.device + ' page'), '. Check it against the maker\'s manual.'); out.append(p);
  });
})();
