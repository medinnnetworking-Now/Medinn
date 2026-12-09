// plates.mjs — clean pixel stills (no dialog box) of chosen moments → plates/<name>.png at 960x540 (exact 3x)
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
import { openDemo, closeServer } from '../../../core/render/page.mjs';
const here = path.dirname(fileURLToPath(import.meta.url)), demo = path.resolve(here, '..');
const PLATES = JSON.parse(fs.readFileSync(path.join(demo, 'plates.json'), 'utf8'));
const { browser, page } = await openDemo(demo, { q: 'nosub=1&plate=1' });
const segs = await page.evaluate(() => window.SEGS);
for (const p of PLATES) {
  const sc = segs.find(s => s.id === p.scene); const L = sc.L[p.line];
  const t = sc.t0 + (L ? L.a : 0) + (p.off || 0);
  await page.evaluate(f => { window.__REMIX = f === 'remix'; window.__ETY = f === 'ety'; }, p.flag || '');
  await page.evaluate(t => window.render(t), t);
  const el = await page.$('#c'); await el.screenshot({ path: path.join(demo, 'plates', p.name + '.raw.png') });
  console.log(p.name, t.toFixed(2));
}
await browser.close(); closeServer();
