const { chromium } = require('playwright');
const path = require('path');
const SRC=process.argv[2]||'concept-note.html', OUT=process.argv[3]||'health-hack-concept-note.pdf';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, SRC));
  await p.evaluate(() => document.fonts.ready);
  // overflow check: content must not spill past the footer of each page
  const r = await p.evaluate(() => [...document.querySelectorAll('.page')].map(pg => {
    const foot = pg.querySelector('.foot').getBoundingClientRect();
    const secs = [...pg.querySelectorAll('.sec')]; const last = secs[secs.length-1].getBoundingClientRect();
    return { gap: Math.round(foot.top - last.bottom), pageH: Math.round(pg.getBoundingClientRect().height) };
  }));
  console.log(JSON.stringify(r));
  await p.emulateMedia({ media: 'print' });
  await p.pdf({ path: path.resolve(__dirname, OUT), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
