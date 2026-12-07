// footage.js — the author's own video, converted live to the cartridge: luminance → palette indices with Bayer dither.
// Real clips: footage/<ID>/NNNN.png (320×180 gray, 6 fps) listed in footage/manifest.json (made by tools/prep_footage.sh). Missing clips draw a labelled stand-in.
import { W, H, C, bayer, hash, clamp } from './px.js';
import { text, textW } from './font.js';

export const RAMPS = {
  gb: [25, 22, 21, 19],                                              // 4 shades → LUT.gb4 olive handheld
  c8: [25, 24, 23, 22, 21, 20, 19, 19],
  warm: [25, 5, 4, 1, 3, 2, 2, 19],
};
let MAN = {}, FR = {};
export async function loadFootage() {
  try { MAN = await (await fetch('./footage/manifest.json')).json(); } catch { MAN = {}; }
  const jobs = [];
  for (const [id, m] of Object.entries(MAN)) {
    FR[id] = [];
    for (let i = 1; i <= m.frames; i++) jobs.push(new Promise(res => {
      const im = new Image(); im.onload = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'); g.drawImage(im, 0, 0, W, H); const d = g.getImageData(0, 0, W, H).data, L = new Uint8Array(W * H); for (let k = 0; k < W * H; k++) L[k] = d[k * 4]; FR[id][i - 1] = L; res(); };
      im.onerror = res; im.src = `./footage/${id}/${String(i).padStart(4, '0')}.png`;
    }));
  }
  await Promise.all(jobs);
}
export const hasClip = id => !!(FR[id] && FR[id].length);

// synthetic stand-in: simple moving shapes per clip, luminance 0..255 at (u,v) in 0..1
function fake(id, u, v, t) {
  let l = 70 + 50 * (1 - v) + 14 * Math.sin(u * 9 + t);
  const blob = (cx, cy, rx, ry, val) => { const d = ((u - cx) / rx) ** 2 + ((v - cy) / ry) ** 2; if (d < 1) l = val; };
  const k = +id.slice(1);
  if (k === 1) { blob(.42 + .02 * Math.sin(t * 1.2), .82, .08, .1, 30); blob(.58 - .02 * Math.sin(t * 1.2), .82, .08, .1, 30); l = v > .7 ? l * .6 : l; }
  else if (k === 2 || k === 3) { l = 40 + 150 * Math.abs(u - .5) ** .6 * (v > .5 ? v : 1 - v); if (k === 3 && u > .35 && u < .65 && v > .2) l = 210 * clamp(.4 + .6 * Math.sin(t * 1.5) ** 2, 0, 1); }
  else if (k === 4 || k === 7) { if (v > .3 && v < .8 && u > .15 && u < .85) l = 215; if (Math.abs(((v * 12) % 1) - .5) < .06 && v > .3 && v < .8) l = 90; blob(.3 + .35 * ((t * .4) % 1), .55, .03, .05, 20); }
  else if (k === 5) { blob(.5, .4, .22, .3, 230); if (u > .48 && u < .52) l = 30; }
  else if (k === 6) { l = 90 + 40 * v; blob(.38, .78, .09, .07, 190); blob(.62, .78, .09, .07, 190); }
  else if (k === 8) { for (let i = 0; i < 5; i++) blob(.12 + i * .19 + .02 * Math.sin(t + i), .55, .07, .3, 210 - i * 8); }
  else if (k === 9) { blob(.5, .6, .18, .22, 70); blob(.5, .42, .22, .05, 200); }
  else if (k === 10) { for (let i = 0; i < 4; i++) blob(.2 + i * .2, .6, .07, .05, 235); }
  else if (k === 11) { blob(.5, .5, .2, .45, 25); if (t % 4 > 2) blob(.5, .7, .1, .1, 210); }
  else blob(.5, .5, .2, .3, 200);
  return clamp(l, 0, 255);
}
// draw into fb region (rx,ry,rw,rh) with a palette ramp (array of indices dark→light)
export function drawFootage(fb, id, t, rx, ry, rw, rh, ramp = RAMPS.gb, label = true) {
  const fr = FR[id], n = ramp.length;
  const frame = fr && fr.length ? fr[Math.min(fr.length - 1, Math.max(0, Math.floor(t * 6)))] : null;
  for (let y = 0; y < rh; y++) for (let x = 0; x < rw; x++) {
    const u = x / (rw - 1), v = y / (rh - 1);
    const L = (frame ? frame[Math.min(H - 1, Math.floor(v * H)) * W + Math.min(W - 1, Math.floor(u * W))] : fake(id, u, v, t)) / 255;
    const q = clamp(L, 0, .999) * (n - 1), b = Math.floor(q), f = q - b;
    fb.px(rx + x, ry + y, ramp[bayer(rx + x, ry + y) < f ? b + 1 : b]);
  }
  if (label && !frame) { const s = id + ' · YOUR FOOTAGE HERE'; const w = textW(s) + 6; fb.rect(rx + 4, ry + 4, w, 9, C.ink); text(fb, s, rx + 7, ry + 5, C.yellow, null); }
}
