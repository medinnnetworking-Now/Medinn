// Render any Medinn Print file: A4 pages, 1080x1350 posters, 1600x400 banners.
// Usage (from the repo root or anywhere):
//   NODE_PATH=$(npm root -g) node editorial/system/render-print.js path/to/file.html [out-base]
// Writes next to the HTML file:
//   .page   -> <out-base>.pdf and <out-base>-p1.png, -p2.png ... (3x, print quality)
//   .poster -> <out-base>-<id or n>.png (2x, 2160x2700)
//   .banner -> <out-base>-banner.png (1x, 1600x400, for Google Form headers)
// Prints a fit check. Pages: gap in px between the last block and the footer; 0 means the page overflows.
// Posters and banners: number of elements spilling past the bottom edge; anything above 0 needs fixing.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const file = path.resolve(process.argv[2] || '');
  if (!process.argv[2]) { console.error('Give an HTML file.'); process.exit(1); }
  const dir = path.dirname(file);
  const base = path.join(dir, process.argv[3] || path.basename(file, '.html'));
  const b = await chromium.launch();

  const open = async (vw, vh, scale) => {
    const p = await b.newPage({ viewport: { width: vw, height: vh }, deviceScaleFactor: scale });
    await p.goto('file://' + file);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(250);
    return p;
  };

  let p = await open(900, 1200, 3);
  const kinds = await p.evaluate(() => ({
    pages: document.querySelectorAll('.page').length,
    posters: document.querySelectorAll('.poster').length,
    banners: document.querySelectorAll('.banner').length,
  }));

  if (kinds.pages) {
    const gaps = await p.evaluate(() => [...document.querySelectorAll('.page')].map(pg => {
      const foot = pg.querySelector('.foot');
      const kids = [...pg.children].filter(e => !e.classList.contains('bub') && !e.classList.contains('foot'));
      const bottom = Math.max(...kids.map(x => x.getBoundingClientRect().bottom));
      const limit = foot ? foot.getBoundingClientRect().top : pg.getBoundingClientRect().bottom;
      return Math.max(0, Math.round(limit - bottom));
    }));
    console.log('pages, gap to footer (0 = overflow):', JSON.stringify(gaps));
    const pgs = await p.$$('.page');
    for (let i = 0; i < pgs.length; i++) await pgs[i].screenshot({ path: `${base}-p${i + 1}.png` });
    await p.emulateMedia({ media: 'print' });
    await p.pdf({ path: base + '.pdf', preferCSSPageSize: true, printBackground: true });
  }

  const spill = sel => p.evaluate(s => [...document.querySelectorAll(s)].map(el => {
    const r = el.getBoundingClientRect();
    return [...el.querySelectorAll('*')].filter(e => !e.classList.contains('bub') && e.getBoundingClientRect().bottom > r.bottom + 1).length;
  }), sel);

  if (kinds.posters) {
    await p.close(); p = await open(1200, 1400, 2);
    console.log('posters, elements past the edge:', JSON.stringify(await spill('.poster')));
    const ps = await p.$$('.poster');
    for (let i = 0; i < ps.length; i++) {
      const id = await ps[i].getAttribute('id');
      await ps[i].screenshot({ path: `${base}-${id || i + 1}.png` });
    }
  }

  if (kinds.banners) {
    await p.close(); p = await open(1700, 500, 1);
    console.log('banners, elements past the edge:', JSON.stringify(await spill('.banner')));
    const bs = await p.$$('.banner');
    for (let i = 0; i < bs.length; i++) await bs[i].screenshot({ path: `${base}-banner${bs.length > 1 ? i + 1 : ''}.png` });
  }

  if (!kinds.pages && !kinds.posters && !kinds.banners) console.log('No .page, .poster or .banner found.');
  await b.close();
})();
