// Builds the combined 2027 PDF; page numbers are rewritten for the full document.
const { chromium } = require('playwright');
const { execSync } = require('child_process');
const T = 8;
const parts = [
  { src: 'plan-2027.html', pages: [1], nums: [1] },
  { src: 'one-pager.html', pages: [1], nums: [2] },
  { src: 'plan-2027.html', pages: [2, 3, 4], nums: [3, 4, 5] },
  { src: '../healthhack/simple-flow.html', pages: [1], nums: [6] },
  { src: '../healthhack/concept-note.html', pages: [1, 2], nums: [7, 8] },
];
(async () => {
  const b = await chromium.launch(); const out = [];
  for (const [k, part] of parts.entries()) {
    const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
    await p.goto('file://' + require('path').resolve(part.src)); await p.evaluate(() => document.fonts.ready);
    await p.evaluate(({ keep, nums, T }) => {
      const pages = [...document.querySelectorAll('.page')];
      pages.forEach((pg, i) => {
        const idx = keep.indexOf(i + 1);
        if (idx < 0) { pg.remove(); return; }
        pg.style.marginBottom = '0';
        const f = pg.querySelector('.foot');
        const last = f && f.lastElementChild;
        if (last && /\d+\s*\/\s*\d+/.test(last.textContent)) last.textContent = `${nums[idx]} / ${T}`;
        else if (f) { const s = document.createElement('span'); s.className = 'mono'; s.style.cssText = 'font-family:Geist Mono,monospace;font-size:9px;letter-spacing:.12em'; s.textContent = `${nums[idx]} / ${T}`; if (getComputedStyle(f).flexDirection === 'column') { f.style.position = 'relative'; s.style.position = 'absolute'; s.style.right = '0'; s.style.bottom = '0'; } f.appendChild(s); }
      });
    }, { keep: part.pages, nums: part.nums, T });
    await p.emulateMedia({ media: 'print' });
    const f = `/tmp/claude-0/s/538032223639/scratchpad/part${k}.pdf`;
    await p.pdf({ path: f, preferCSSPageSize: true, printBackground: true }); out.push(f); await p.close();
  }
  await b.close();
  execSync(`pdfunite ${out.join(' ')} medinn-2027-full-plan.pdf`);
})();
