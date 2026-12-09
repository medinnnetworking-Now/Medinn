// scenes.js — the twelve places + the overworld road. Each draw(fb, st) returns {lut, regions?, mos?, shake?, pick?, lutB?}
import { W, H, FB, C, T, LUT, RGB, NPAL, darken, whiten, bayer, bayer8, hash, vnoise, clamp, ss, eio, eo, lerp } from './px.js';
import { text, textW, textOutlined } from './font.js';
import { ceilLight, clock, board, plant, curtain, monitor, locker, exitSign, sanitizer, shelf, desk, banner, skeleton, KIND, scaleBlit, layer, outline, person, bubble, tag, chair, bench, bed, drip, door, windowPane, floorTiles, wallFill, logbook, meter } from './sprites.js';
import { win, card, hand, portrait } from './ui.js';
import { drawFootage, RAMPS } from './footage.js';

const Y0 = 118;
const RM = () => !!(typeof window !== 'undefined' && window.__REMIX);   // remix mode: the same rooms, run on Dr. Surname / first names instead of Sir
const ETY = () => !!(typeof window !== 'undefined' && window.__ETY);
const mk = fn => { const L = new Uint32Array(256); for (let i = 0; i < NPAL; i++) { const c = i >= 32 ? RGB[i] : fn(RGB[i]); L[i] = (255 << 24) | (c[2] << 16) | (c[1] << 8) | c[0]; } return L; };
const cl = v => Math.max(0, Math.min(255, v | 0));
export const LUTX = {
  warm: mk(([r, g, b]) => [cl(r * 1.12 + 10), cl(g * .95 + 4), cl(b * .7)]),
  g1: mk(([r, g, b]) => { const l = .3 * r + .59 * g + .11 * b; return [cl(l + (r - l) * .6), cl(l + (g - l) * .6), cl(l + (b - l) * .6)]; }),
  g2: mk(([r, g, b]) => { const l = .3 * r + .59 * g + .11 * b; return [cl(l + (r - l) * .32), cl(l + (g - l) * .32), cl(l + (b - l) * .4)]; }),
  g3: mk(([r, g, b]) => { const l = .3 * r + .59 * g + .11 * b; return [cl(l * .9 + (r - l) * .12), cl(l * .92 + (g - l) * .12), cl(l + (b - l) * .2 + 6)]; }),
  cold: mk(([r, g, b]) => { const l = .3 * r + .59 * g + .11 * b; return [cl(l * .75), cl(l * .9), cl(l * 1.12 + 8)]; }),
};
const ctext = (fb, s, cx, y, c, sh = C.ink, sc = 1) => text(fb, s, Math.round(cx - textW(s, sc) / 2), y, c, sh, sc);
const ph = (st, id) => st.t - (st.L[id] ? st.L[id].a : 1e9);
const stars = (fb, t, h) => { for (let i = 0; i < 70; i++) { const x = (hash(i, 1) * W) | 0, y = (hash(i, 2) * h) | 0; if (((t * 2 + hash(i, 3) * 9) | 0) % 5) fb.px(x, y, hash(i, 4) > .8 ? C.white : C.steel); } };
function shadow(fb, x, y, r) { for (let dx = -r; dx <= r; dx++) for (let dy = -1; dy <= 1; dy++) { if ((dx / r) ** 2 + (dy / 1.6) ** 2 <= 1 && bayer(x + dx, y + dy) < (dy === 0 ? .85 : .45)) fb.px(x + dx, y + dy, C.night); } }
function crowd(fb, list) { list.forEach((p, i) => { if (p.seed === undefined && p.kind !== 'hero') p.seed = i + 3; }); const l = layer(); const ord = list.slice().sort((a, b) => a.y - b.y); ord.forEach(p => { if (p.pose !== 'sit' && p.pose !== 'sitslump') shadow(fb, Math.round(p.x), Math.round(p.y), Math.round(6 * (KIND[p.kind || 'hero'].u * 1.62))); }); ord.forEach(p => person(l, p.x, p.y, p)); outline(l); fb.blit(l, 0, 0); }
// memory flash: the author's footage as a cartridge screen (thumbnail expands, mosaic, plays in 4 greens)
const FLASH = (fb, st, id, a, dur, regions) => {
  const p = st.t - a; if (p < 0 || p > dur) return null;
  const u = eo(clamp(p / .4, 0, 1)), x0 = Math.round(lerp(130, 0, u)), y0 = Math.round(lerp(60, 0, u)), w = Math.round(lerp(60, W, u)), h = Math.round(lerp(34, H, u));
  const out = clamp((dur - p) / .35, 0, 1), mos = p < .4 ? Math.round(10 * (1 - p / .4)) + 1 : out < 1 ? Math.round(10 * (1 - out)) + 1 : 1;
  drawFootage(fb, id, p, x0, y0, w, h, RAMPS.gb);
  regions.push({ x: x0, y: y0, w, h, lut: LUT.gb4 });
  return mos;
};

// ———————— overworld road (between scenes) ————————
export const NODES = ['WARD ROUND HALL', 'THE CORRIDOR', 'LOGBOOK TOWN', 'ROSTER HALL', 'THE CLASS', 'SIGNATURE GATE', 'HIDDEN CURRICULUM', 'FEAR & RESPECT', 'THE BEDSIDE', 'INDUCTION HALL', 'THE LONG LIST', 'SAVE POINT'];
export const NSUB = ['2½ hours, on our feet', 'when a professor walks in', '1st year · Anatomy', 'Obstetrics', 'Final year · Medicine', 'house surgeons and a signature', 'how it reproduces itself', 'two silent rooms', 'the patient asks', 'ask, don\'t assume', 'what a chair cannot fix', 'is anyone sitting yet?'];
const NX = i => 120 + i * 190;
export function overworld(fb, st, from, to, hopLen) {
  const t = st.t, walk = clamp((t - .5) / (hopLen - 1.5), 0, 1), hx = lerp(NX(from) + 22, NX(to) - 26, eio(walk)), cam = Math.round(hx - 130);
  fb.gradV(0, 0, W, H, [C.green, C.green, C.dgreen]);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const wx = x + cam; if (hash(wx >> 2, y >> 2, 5) > .86 && bayer(x, y) < .5) fb.px(x, y, C.lime); else if (hash(wx >> 1, y >> 1, 6) > .94) fb.px(x, y, C.dgreen); }
  const roadY = x => 96 + Math.round(5 * Math.sin(x / 55));
  for (let x = 0; x < W; x++) { const wx = x + cam, ry = roadY(wx); fb.rect(x, ry, 1, 14, C.sand); fb.px(x, ry, C.tan); fb.px(x, ry + 13, C.tan); if (hash(wx, 7) > .93) fb.px(x, ry + 3 + (hash(wx, 8) * 8 | 0), C.tan); }
  for (let k = Math.floor(cam / 22) - 1; k < Math.ceil((cam + W) / 22) + 1; k++) {
    const wx = k * 22 + (hash(k, 9) * 14 | 0), up = hash(k, 10) > .5, ty = up ? 90 - 56 + (hash(k, 11) * 30 | 0) : 126 + (hash(k, 12) * 30 | 0);
    if (up && ty > 40 && ty < 60) continue;
    const x = wx - cam; fb.rect(x + 3, ty + 9, 3, 5, C.dbrown); fb.disc(x + 4, ty + 5, 6, C.dgreen); fb.disc(x + 3, ty + 3, 4, C.green); fb.px(x + 2, ty + 1, C.lime);
  }
  for (let i = 0; i < NODES.length; i++) {
    const x = NX(i) - cam; if (x < -50 || x > W + 50) continue;
    const reached = hx >= NX(i) - 30 || i <= from;
    fb.rect(x - 14, 62, 28, 22, C.white); fb.rect(x - 14, 78, 28, 6, C.silver); fb.rect(x - 4, 70, 8, 14, C.dbrown); fb.rect(x + 6, 66, 6, 6, C.cyan);
    for (let j = 0; j < 9; j++) fb.hline(x - 17 + j, x + 17 - j, 54 + j, j % 2 ? C.red : C.crimson);
    fb.rect(x - 14, 84, 28, 1, C.ink);
    const nm = NODES[i].length > 14 ? NODES[i].split(' ')[0] : NODES[i]; ctext(fb, nm, x, 88, reached ? C.white : C.steel, C.night);
  }
  const l = layer(), ry = roadY(hx) + 12;
  person(l, Math.round(hx - cam), ry, { kind: 'hero', pose: 'walk' + (Math.floor(t * 8) % 4), f: 1, t }); outline(l); fb.blit(l, 0, 0);
  const bp = ss(0, .5, t) * (1 - ss(hopLen - 1.2, hopLen - .8, t));
  if (bp > 0) { const dy = Math.round(-44 * (1 - bp)); win(fb, 50, 4 + dy, 220, 40, 'author'); ctext(fb, 'TOWN ' + (to + 1) + ' OF ' + NODES.length, 160, 12 + dy, C.yellow, C.night); ctext(fb, NODES[to], 160, 23 + dy, C.white, C.night); ctext(fb, NSUB[to], 160, 34 + dy, C.silver, C.night); }
  const out = hopLen - t, swirl = out < .9 ? 1 - out / .9 : 0;
  return { lut: darken(LUT.full, 1 - clamp(t / .4, 0, 1)), swirl };
}

// ———————— 0 TITLE + compulsory name ————————
function sTitle(fb, st) {
  const t = st.t, na = st.L.name.a;
  if (t < na) {
    fb.gradV(0, 0, W, Y0 + 14, [C.ink, C.night, C.dslate, C.dslate]); stars(fb, t, 80);
    fb.rect(0, Y0 + 6, W, 30, C.slate); fb.hline(0, W - 1, Y0 + 6, C.steel);
    const kinds = ['student', 'intern', 'hero', 'intern', 'jr', 'student', 'sr'], cs = [];
    kinds.forEach((k, i) => cs.push({ kind: k, x: 40 + i * 38, y: 126 + (i % 2) * 4, t, ache: t > 1.5, seed: i, f: i > 3 ? -1 : 1, mood: 'flat' }));
    cs.push({ kind: 'prof', x: 288, y: 128, f: -1, t, pose: 'point' }); crowd(fb, cs);
    textOutlined(fb, 'STANDING', 160 - Math.round(textW('STANDING', 3) / 2), 22, (y) => y < 3 ? C.yellow : y < 5 ? C.amber : C.orange, C.ink, 3);
    ctext(fb, 'A WARD ROUND IN 16 BITS', 160, 56, C.silver, C.ink); ctext(fb, 'BEFORE I LEAVE MEDICAL COLLEGE  ·  003', 160, 68, C.steel, C.ink);
    if (t > 1.8 && Math.floor(t * 2) % 2 === 0) ctext(fb, 'PRESS START', 160, 90, C.white, C.ink);
    if (!/plate=1/.test(location.search)) ctext(fb, 'DRAFT CUT · PLACEHOLDER VOICE', 160, 3, C.steel, null);
    return { lut: darken(LUT.full, 1 - clamp(t / .8, 0, 1)) };
  }
  const p = t - na;
  fb.rect(0, 0, W, H, C.night); for (let i = 0; i < 60; i++) fb.px((hash(i, 1) * W) | 0, (hash(i, 2) * 130) | 0, C.dslate);
  win(fb, 20, 8, 280, 118, 'author'); ctext(fb, 'ENTER YOUR NAME', 160, 16, C.yellow, C.night);
  const nm = 'INTERN'; let x = 60; text(fb, nm.slice(0, Math.min(6, Math.floor(p * 8))), x, 34, C.white, C.night); x += textW(nm) + 6;
  const sir = 'SIR'; for (let i = 0; i < 3; i++) if (p > 1.4 + i * .5) text(fb, sir[i], x + i * 7, 34, Math.floor(p * 8) % 2 ? C.red : C.hot, C.night);
  for (let i = 0; i < 12; i++) fb.hline(58 + i * 8, 62 + i * 8, 46, C.steel);
  ['ABCDEFGHI', 'JKLMNOPQR', 'STUVWXYZ.'].forEach((r, j) => [...r].forEach((ch, i) => text(fb, ch, 70 + i * 15, 56 + j * 12, C.white, C.night)));
  const endOn = p > 3, deny = p > 3.6 && p < 5;
  win(fb, 230, 92, 52, 18, endOn ? 'crit' : 'author'); ctext(fb, 'END', 256, 98, deny ? C.steel : C.white, C.night);
  if (deny && Math.floor(p * 10) % 2) text(fb, '×', 270, 98, C.red, C.night);
  const hx = p < 1 ? 70 : p < 3 ? 70 + 15 * (Math.floor(p * 3) % 9) : 214 + (deny ? Math.round(Math.sin(p * 40) * 2) : 0), hy = p < 3 ? 56 + (Math.floor(p * 2) % 3) * 12 : 98;
  hand(fb, hx, hy, t);
  return { lut: LUT.full };
}

// ———————— 1 WARD ROUND ————————
function sWard(fb, st) {
  const t = st.t, last = st.L['06'].b, p = clamp(t / last, 0, 1);
  wallFill(fb, Y0, C.silver, C.white); floorTiles(fb, Y0, C.silver, C.steel);
  windowPane(fb, 160, 22, 36, 30); windowPane(fb, 204, 22, 36, 30);
  fb.rect(250, 22, 44, 28, C.ink); drawFootage(fb, 'F2', t, 252, 24, 40, 24, RAMPS.c8, false); fb.rect(268, 50, 8, 3, C.slate);
  ceilLight(fb, 150); ceilLight(fb, 262); curtain(fb, 0, 40, 30, 74, C.teal, C.green); plant(fb, 304, Y0 + 14, 1); monitor(fb, 108, 34, t);
  bed(fb, 118, Y0 + 8, { patient: 'lie' }); drip(fb, 100, Y0 + 8, t);
  const ache = RM() ? false : p > .15;
  if (RM()) { chair(fb, 84, Y0 + 16, 1.25); crowd(fb, [{ kind: 'hero', x: 84, y: Y0 + 16, pose: 'sit', t, mood: 'hope' }, { kind: 'intern', x: 60, y: Y0 + 14, t, mood: 'hope' }, { kind: 'sr', x: 190, y: Y0 + 12, f: -1, t }, { kind: 'jr', x: 208, y: Y0 + 16, f: -1, t }, { kind: 'student', x: 226, y: Y0 + 12, f: -1, t }, { kind: 'prof', x: 176, y: Y0 + 10, f: -1, t }]); tag(fb, 176, Y0 - 62, 'DR. X', C.amber); bubble(fb, 190, Y0 - 78, 'WHAT\'S YOUR READ?', { col: C.navy }); bubble(fb, 100, Y0 - 52, 'MY READ, DR. X...', { fill: C.cyan, col: C.ink }); win(fb, 4, 4, 140, 20, 'ev'); text(fb, 'WARD ROUND · REMIX', 12, 11, C.yellow, C.ink); return { lut: LUT.full }; }
  crowd(fb, [
    { kind: 'hero', x: 84, y: Y0 + 10, ache, t, seed: 1, mood: p > .6 ? 'sad' : 'neutral' }, { kind: 'intern', x: 66, y: Y0 + 14, ache, t, seed: 2 },
    { kind: 'sr', x: 190, y: Y0 + 12, ache, t, f: -1, seed: 3 }, { kind: 'jr', x: 208, y: Y0 + 16, ache, t, f: -1, seed: 4 },
    { kind: 'student', x: 226, y: Y0 + 12, ache, t, f: -1, seed: 5 }, { kind: 'intern', x: 52, y: Y0 + 9, ache, t, seed: 6 },
    { kind: 'prof', x: 176, y: Y0 + 10, f: -1, t, pose: 'point' }]);
  tag(fb, 176, Y0 - 62, 'PROFESSOR', C.amber);
  if (ph(st, '03') > 1.2 && Math.floor(t * 1.4) % 2 === 0) bubble(fb, 178, Y0 - 68, 'WHY?', { col: C.crimson });
  win(fb, 4, 4, 140, 34, 'author'); meter(fb, 10, 11, 128, 'STAND', 1 - p * .92, p < .6 ? C.lime : C.orange, p < .6 ? C.green : C.red);
  const mins = Math.floor(p * 150); text(fb, 'ROUND ' + Math.floor(mins / 60) + ':' + String(mins % 60).padStart(2, '0') + ' / 2:30', 10, 24, C.silver, C.night);
  if (p > .35 && Math.floor(t * 2) % 8 < 2) text(fb, 'LEGS ACHING...', 150, 8, C.orange, C.ink);
  const regions = []; const mos = FLASH(fb, st, 'F1', st.L['04'].a + 1.4, 2.6, regions);
  return { lut: p < .3 ? LUT.full : p < .55 ? LUTX.g1 : p < .8 ? LUTX.g2 : LUTX.g3, regions, mos };
}

// ———————— 2 CORRIDOR ————————
function sCorridor(fb, st) {
  const t = st.t, dp = ph(st, '07'), up = RM() ? false : dp > 1.2, open = clamp((dp - .5) / .5, 0, 1);
  wallFill(fb, Y0, C.slate, C.steel); floorTiles(fb, Y0, C.steel, C.slate);
  for (let i = 0; i < 5; i++) { fb.rect(20 + i * 62, 30, 20, 40, C.ink); fb.rect(22 + i * 62, 32, 16, 36, C.dslate); }
  for (let i = 0; i < 5; i++) ceilLight(fb, 24 + i * 62, 3, 30);
  board(fb, 44, 34, 34, 26); sanitizer(fb, 126, 104); plant(fb, 236, Y0 + 14, 1); fb.rect(0, Y0 + 22, W, 2, C.amber);
  door(fb, 270, Y0 + 2, open, 24, 56); exitSign(fb, 282, 50);
  bench(fb, 30, Y0 + 12, 96);
  const cs = [['hero', 54], ['intern', 78], ['student', 100]].map(([k, x], i) => ({ kind: k, x, y: Y0 + 12, pose: up ? 'stand' : 'sit', f: 1, t, seed: i, mood: up && k === 'hero' ? 'flat' : 'neutral', dy: 0 }));
  const sx = 262 - 40 * ss(1, 3.5, dp);
  if (open > .6) cs.push({ kind: 'prof', x: Math.round(sx), y: Y0 + 8, f: -1, t, pose: 'walk' + (Math.floor(t * 8) % 4) });
  crowd(fb, cs);
  if (RM()) { if (open > .6) { tag(fb, Math.round(sx), Y0 - 62, 'DR. Y', C.amber); bubble(fb, Math.round(sx), Y0 - 70, 'MORNING!', { col: C.navy }); } if (dp > 1.8) bubble(fb, 66, Y0 - 38, 'MORNING, DR. Y', { fill: C.cyan }); win(fb, 4, 4, 150, 20, 'ev'); text(fb, 'CORRIDOR · REMIX', 12, 11, C.yellow, C.ink); return { lut: LUT.full }; }
  if (open > .6) { tag(fb, Math.round(sx), Y0 - 62, 'PROFESSOR'); bubble(fb, Math.round(sx), Y0 - 70, '!', {}); }
  if (up && dp < 6) bubble(fb, 54, Y0 - 38, Math.floor(dp * 3) % 2 ? 'SIR?' : 'STAND!', { col: C.crimson });
  if (dp > 2.2 && dp < 9) { win(fb, 106, 34, 64, 34, 'author'); text(fb, 'SIT', 128, 42, C.white, C.night); text(fb, 'STAND', 128, 55, C.white, C.night); const hy = dp < 4.5 ? 44 + Math.round(Math.sin(dp * 3)) : dp < 6 ? 44 : 57; hand(fb, 113, hy - 2 + (hy > 50 ? 1 : 0) + 0, t, dp > 5 || dp < 3.5); }
  const a9 = ph(st, '09'), a10 = ph(st, '10');
  if (a9 > 0 && a10 < 0) { win(fb, 168, 6, 146, 52, 'author'); text(fb, 'EMERGENCY TEAM', 176, 12, C.yellow, C.night); ['LEAD', 'AIRWAY', 'DRUGS', 'RECORD'].forEach((s, i) => { const x = 176 + (i % 2) * 64, y = 24 + (i >> 1) * 12; text(fb, s, x, y, C.white, C.night); if (a9 > .8 + i * .6) text(fb, '+', x + 40, y, C.lime, C.night); }); text(fb, 'ROLES CLEAR', 176, 47, C.lime, C.night); }
  if (a10 > 0) { win(fb, 168, 6, 146, 52, 'crit'); text(fb, 'ROLE', 178, 14, C.white, C.ink); text(fb, '+', 208, 14, C.white, C.ink); text(fb, 'DEFERENCE', 220, 14, C.red, C.ink); const n = Math.min(6, Math.floor(a10 * 2)); for (let i = 0; i < n; i++) { const x0 = 178 + i * 20; fb.line(x0, 28, x0 + 18, 42, C.red); fb.line(x0 + 18, 28, x0, 42, C.hot); } text(fb, 'ENTANGLED', 190, 47, C.orange, C.ink); }
  const regions = []; const mos = FLASH(fb, st, 'F3', st.L['07'].a + .1, 2.2, regions);
  return { lut: LUTX.g1, regions, mos };
}

// ———————— 3 LOGBOOK TOWN ————————
function sLogbook(fb, st) {
  const t = st.t, p12 = ph(st, '12');
  wallFill(fb, Y0, C.tan, C.sand); floorTiles(fb, Y0, C.brown, C.dbrown);
  windowPane(fb, 20, 20, 50, 40, C.yellow, C.orange);
  fb.rect(140, 100, 180, 6, C.dbrown); fb.rect(146, 106, 4, 14, C.dbrown); fb.rect(306, 106, 4, 14, C.dbrown);
  shelf(fb, 74, 10, 58, 2, 'jars'); skeleton(fb, 100, Y0 + 4);
  logbook(fb, 150, 14, 160, 86);
  text(fb, 'ANATOMY POSTING', 158, 20, C.dbrown, null); text(fb, 'REFLECTION', 158, 30, C.dbrown, null);
  ['Dr. ------- took us', 'through the plexus.', 'Dr. ------- showed', 'the dissection.', 'Dr. ------- and group', 'were kind to teach.'].forEach((s, i) => text(fb, s, 158, 44 + i * 9, C.umber, null)); 
  const pa = ph(st, '11'); if (pa > 4 && !RM()) { const k = Math.floor((pa - 4) * 2) % 2; fb.hline(158, 240, 52, k ? C.red : C.hot); text(fb, 'SIR?', 246, 44, k ? C.red : C.hot, null); }
  const cs = [{ kind: 'hero', x: 128, y: Y0 + 6, f: 1, t, pose: p12 > 0 ? 'stand' : 'hold', mood: p12 > 1 ? (RM() ? 'hope' : 'sad') : 'neutral' }];
  const sx = 300 - Math.round(70 * ss(0, 1.2, p12));
  if (p12 > 0) cs.push({ kind: 'prof', x: sx, y: Y0 + 6, f: -1, t, pose: p12 > 2 ? 'point' : 'stand' });
  crowd(fb, cs);
  if (p12 > 0 && RM()) { bubble(fb, sx, Y0 - 78, 'NICE NOTES.', { col: C.navy }); tag(fb, sx, Y0 - 66, 'DR. Z', C.amber); win(fb, 4, 4, 150, 20, 'ev'); text(fb, 'LOGBOOK · REMIX', 12, 11, C.yellow, C.ink); }
  else if (p12 > 0) { bubble(fb, sx, Y0 - 78, 'COME HERE', { fill: C.pink, col: C.crimson }); tag(fb, sx, Y0 - 66, 'PROFESSOR'); }
  if (p12 > 1.6) bubble(fb, 128, Y0 - 42, RM() ? 'THANK YOU, DR. Z' : '!', RM() ? { fill: C.cyan } : {});
  const regions = []; const mos = RM() ? null : (FLASH(fb, st, 'F5', st.L['11'].a + .2, 2.0, regions) || FLASH(fb, st, 'F4', st.L['11'].a + 3.2, 2.2, regions));
  return { lut: LUTX.warm, regions, mos };
}

// ———————— 4 ROSTER HALL ————————
function sRoster(fb, st) {
  const t = st.t, a14 = ph(st, '14'), a15 = ph(st, '15'), a16 = ph(st, '16');
  wallFill(fb, Y0, C.dslate, C.slate); floorTiles(fb, Y0, C.steel, C.slate);
  win(fb, 40, 16, 150, 76, 'ink'); ctext(fb, 'OBSTETRICS · DUTY ROSTER', 115, 22, C.ink, null); fb.hline(46, 184, 32, C.ink);
  for (let r = 0; r < 5; r++) { text(fb, ['MON', 'TUE', 'WED', 'THU', 'FRI'][r], 48, 38 + r * 10, C.ink, null); text(fb, RM() ? (r < 2 ? 'NIGHT · WARD 4' : r === 3 ? 'OFF' : 'DAY · OPD') : (r < 2 ? 'NIGHT ??' : r === 3 ? '???' : 'DAY ?'), 90, 38 + r * 10, RM() ? C.green : C.crimson, null); fb.hline(88, 180, 46 + r * 10, C.steel); }
  clock(fb, 214, 18, t * 2); board(fb, 238, 8, 66, 34); plant(fb, 18, Y0 + 14, 1); ceilLight(fb, 90); ceilLight(fb, 250);
  crowd(fb, [{ kind: 'hero', x: 70, y: Y0 + 8, f: 1, t, mood: a15 > 0 ? 'sad' : 'neutral' }, { kind: 'sr', x: 238, y: Y0 + 8, f: -1, t, pose: a15 > 0 ? 'point' : 'stand' }]); if (!RM()) tag(fb, 238, Y0 - 52, 'PROFESSOR');
  if (RM()) { tag(fb, 238, Y0 - 52, 'DR. W', C.amber); if (a14 > .6) bubble(fb, 76, Y0 - 38, 'DUTY LIST, DR. W?', { fill: C.cyan }); if (a15 > 0) bubble(fb, 214, Y0 - 56, 'SURE. HERE YOU GO.', { col: C.navy }); win(fb, 4, 4, 150, 20, 'ev'); text(fb, 'ROSTER · REMIX', 12, 11, C.yellow, C.ink); return { lut: LUT.full }; }
  if (a14 > .6 && a15 < 0) bubble(fb, 76, Y0 - 38, 'DUTY?', {});
  if (a15 > 0) { const bs = ['WHICH COLLEGE?', 'ARE YOU AN FMG?']; for (let i = 0; i <= Math.min(1, Math.floor(a15 / 1.6)); i++) bubble(fb, 214 - 24 * i, Y0 - 56 - 16 * i, bs[i], { fill: C.pink, col: C.crimson }); }
  if (a16 > 0.2) { win(fb, 96, 4, 128, 17, 'crit'); ctext(fb, 'A QUESTION  >  A VERDICT', 160, 9, C.white, C.ink); }
  return { lut: LUTX.g2, shake: a15 > 0 && a15 < .3 ? [Math.round(Math.sin(a15 * 80) * 2), 0] : null };
}

// ———————— 5 THE CLASS ————————
function sClass(fb, st) {
  const t = st.t, a17 = ph(st, '17'), a19 = ph(st, '19'), a20 = ph(st, '20'), tr = a19 > 0.2;
  wallFill(fb, Y0, C.dslate, C.slate); floorTiles(fb, Y0, C.slate, C.dslate);
  fb.rect(220, 20, 70, 44, C.night); fb.rect(222, 22, 66, 40, C.dslate); text(fb, 'MEDICINE', 234, 36, C.white, null); fb.rect(220, 64, 70, 2, C.dbrown);
  windowPane(fb, 16, 20, 40, 32, C.cyan, C.blue); windowPane(fb, 66, 20, 40, 32, C.cyan, C.blue); clock(fb, 150, 20, t * 2); ceilLight(fb, 110); ceilLight(fb, 170, 3, 30);
  const dig = clamp(1 - Math.max(0, a17) / (st.L['19'].a - st.L['17'].a + 3), 0, 1);
  const rows = []; for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) rows.push({ kind: ['student', 'intern'][(r + c) % 2], x: 22 + c * 52 + r * 10, y: Y0 + 4 + r * 7, pose: 'sit', f: 1, t: tr ? 0 : t, seed: r * 4 + c, mood: tr ? 'flat' : 'neutral' });
  rows.splice(5, 1);
  crowd(fb, [...rows, { kind: 'hero', x: 88, y: Y0 + 10, pose: 'sit', f: 1, t, mood: a17 > 2 ? 'sad' : 'neutral', tear: tr }, { kind: 'prof', x: 240, y: Y0 + 8, f: -1, t: tr ? 0 : t, pose: 'point' }]);
  for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) if (!(r * 4 + c === 5)) desk(fb, 22 + c * 52 + r * 10 - 12, Y0 + 11 + r * 7, 26);
  tag(fb, 240, Y0 - 64, 'PROFESSOR');
  [['SO MUCH THINKING!', .5], ['STRESS...!', 3.2], ['LOOK AT THAT HAIR!', 6.2]].forEach(([s, a]) => { if (a17 > a && a17 < a + 2.6 && a19 < 0) bubble(fb, 236, Y0 - 76, s, { fill: C.pink, col: C.crimson }); });
  if (a17 > 1 && !tr) for (let i = 0; i < Math.min(8, Math.floor((a17 - 1) * 1.6)); i++) { const x = 50 + (hash(i, 3) * 150 | 0), yy = (Y0 - 16 - ((t * 20 + hash(i, 4) * 40) % 40)) | 0; if (Math.floor(t * 6 + i) % 3) text(fb, 'HA', x, yy, C.silver, null); }
  win(fb, 214, 6, 98, 24, 'author'); meter(fb, 220, 13, 88, 'DIGNITY', tr ? 0 : dig * .85 + .08, C.cyan, C.blue); if (tr) ctext(fb, '- - -', 262, 22, C.red, C.night);
  if (tr) {
    fb.rect(0, 0, W, H, C.ink); fb.gradV(0, 0, W, Y0 + 14, [C.ink, C.night]);
    const pl = portrait('hero', 'tear', t); const big = layer(); scaleBlit(big, pl, 96, 4, 4); outline(big); fb.blit(big, 0, 0);
  }
  const regions = []; const mos = FLASH(fb, st, 'F6', st.L['20'].a + 2.5, 2.4, regions);
  return { lut: tr ? LUT.c4 : (a17 < 0 ? LUTX.g2 : LUTX.g3), regions, mos };
}

// ———————— 6 SIGNATURE GATE (the one battle) ————————
function sGate(fb, st) {
  const t = st.t, a22 = ph(st, '22'), a25 = ph(st, '25'), a26 = ph(st, '26');
  fb.gradV(0, 0, W, 90, [C.night, C.plum, C.crimson]); fb.rect(0, 90, W, 50, C.umber); for (let x = 0; x < W; x += 2) fb.px(x, 90 + (hash(x, 1) * 6 | 0), C.dbrown);
  const bx = 190, by = 96, flinch = a26 > 4 && a26 < 4.7 ? Math.round(Math.sin(a26 * 50) * 2) : 0, X = bx + flinch;
  fb.rect(X - 36, by - 66, 72, 66, C.ink); fb.rect(X - 34, by - 64, 68, 64, C.dslate); fb.rect(X - 30, by - 60, 28, 60, C.slate); fb.rect(X + 2, by - 60, 28, 60, C.slate); fb.rect(X - 1, by - 60, 2, 60, C.ink);
  fb.rect(X - 38, by - 72, 76, 8, C.ink); fb.rect(X - 36, by - 70, 72, 4, C.steel);
  fb.disc(X - 12, by - 40, 5, RM() ? C.lime : C.red); fb.disc(X + 12, by - 40, 5, RM() ? C.lime : C.red); fb.disc(X - 12, by - 40, 2, C.white); fb.disc(X + 12, by - 40, 2, C.white);
  fb.rect(X - 14, by - 24, 28, 10, C.ink); text(fb, RM() ? 'OK' : 'SIR', X - (RM() ? 4 : 8), by - 22, RM() ? C.lime : C.red, null);
  fb.rect(X + 40, by - 30, 4, 26, C.amber); fb.rect(X + 40, by - 8, 4, 8, C.ink); fb.rect(X + 38, by - 34, 8, 4, C.red);
  const l = layer(); person(l, 266, by + 18, { kind: 'jr', f: -1, t, pose: a22 > 0 ? 'point' : 'stand' }); person(l, 44, 130, { kind: 'hero', f: 1, t, u: 1.9, mood: a26 > 0 ? 'flat' : 'neutral' }); outline(l); fb.blit(l, 0, 0);
  if (RM()) { tag(fb, 276, by - 42, 'DR. V', C.amber); win(fb, 4, 4, 160, 28, 'ev'); text(fb, 'THE DOOR · OPEN', 10, 9, C.yellow, C.ink); meter(fb, 10, 21, 148, 'DOOR', 1, C.lime, C.green); win(fb, 70, 36, 244, 30, 'ink'); text(fb, 'FAIR POINT. LET\'S LOOK AT THE', 78, 41, C.ink, null); text(fb, 'DUTY LIST TOGETHER.', 78, 53, C.ink, null); win(fb, 84, 98, 130, 30, 'author'); text(fb, 'YOU', 90, 103, C.white, C.night); meter(fb, 90, 114, 118, 'ASK', 1, C.lime, C.green); return { lut: LUT.full }; }
  tag(fb, 276, by - 42, 'JR RESIDENT');
  win(fb, 4, 4, 160, 28, 'crit'); text(fb, 'THE UNWRITTEN RULE', 10, 9, C.white, C.ink); text(fb, 'LV ??', 136, 9, C.silver, C.ink);
  const hp = a26 > 4 ? lerp(1, .58, ss(4, 4.5, a26)) : 1; meter(fb, 10, 21, 148, 'HP', hp, C.lime, C.green);
  win(fb, 84, 98, 130, 30, 'author'); text(fb, 'YOU', 90, 103, C.white, C.night); const sp = a25 > 0 ? clamp(1 - (a25 / 6) * .35, .4, 1) : 1; meter(fb, 90, 114, 118, 'STAND', a26 > 4 ? sp - .2 * ss(4, 4.5, a26) : sp, C.lime, C.green);
  if (a22 > 0 && a22 < 9 && st.ml) { win(fb, 70, 36, 244, 30, 'ink'); fb.blit(st.ml, 78, 41); }
  if (a25 > 0 && a25 < 3) { win(fb, 80, 38, 224, 17, 'crit'); ctext(fb, 'SIGNATURE WITHHELD?', 192, 44, C.white, C.ink); }
  if (a26 > 0.6 && a26 < 9) {
    win(fb, 222, 84, 96, 42, 'author'); text(fb, 'COMPLY', 242, 92, C.white, C.night); text(fb, 'STAY SILENT', 242, 104, C.white, C.night); text(fb, 'ASK', 242, 116, C.yellow, C.night);
    const cy = 91 + (a26 < 1.6 ? 0 : a26 < 2.6 ? Math.round(12 * ss(1.6, 1.7, a26)) : a26 < 3.2 ? 12 + Math.round(12 * ss(2.6, 2.7, a26)) : 24);
    hand(fb, 228, cy, t, a26 > 3.4);
  }
  if (a26 > 3.9 && a26 < 7.5) { win(fb, 74, 8, 232, 17, 'author'); ctext(fb, a26 < 5 ? 'YOU asked.' : 'The Unwritten Rule flinched.  STAND -20', 190, 14, C.white, C.night); }
  const regions = []; const mos = FLASH(fb, st, 'F7', st.L['24'].a + 2.2, 2.2, regions);
  return { lut: LUT.full, shake: a25 > .6 && a25 < 1.0 ? [Math.round(Math.sin(a25 * 60) * 2), 0] : null, regions, mos };
}

// ———————— 7 HIDDEN CURRICULUM (cave) ————————
function sCave(fb, st) {
  const t = st.t;
  fb.rect(0, 0, W, H, C.ink); fb.gradV(0, 0, W, 130, [C.ink, C.night, C.dslate]);
  for (let x = 0; x < W; x++) { const h = 20 + Math.round(10 * vnoise(x / 18)) + Math.round(6 * vnoise(x / 5)); fb.rect(x, 0, 1, h, C.dslate); fb.px(x, h, C.steel); fb.rect(x, Y0 + 8 + Math.round(3 * vnoise(x / 12)), 1, 30, C.night); }
  for (const tx of [40, 160, 280]) { fb.rect(tx, 50, 2, 8, C.dbrown); const f = Math.floor(t * 8 + tx) % 3; fb.disc(tx + 1, 46, 4 - (f === 2 ? 1 : 0), C.orange); fb.disc(tx + 1, 45, 2, C.yellow); }
  const cs = [], n = 6;
  for (let i = 0; i < n; i++) { const x = ((t * 22 + i * 62) % (n * 62)) - 40, kind = x > 250 ? 'prof' : x > 170 ? 'sr' : (i % 2 ? 'intern' : 'student'); cs.push({ kind, x: Math.round(x), y: Y0 + 10, f: 1, t, pose: 'walk' + (Math.floor(t * 8) % 4) }); }
  crowd(fb, cs);
  fb.rect(166, 30, 8, 92, C.steel); fb.rect(162, 26, 16, 6, C.silver); ctext(fb, 'YEARS', 170, 18, C.silver, C.ink);
  const a30 = ph(st, '30'), a31 = ph(st, '31');
  if (a30 > 0 && a31 < 0) { card(fb, 40, 6, 240, 84, 'SURVEY CARD · SOUTH INDIAN COLLEGE'); text(fb, '240 STUDENTS ASKED', 52, 28, C.white, C.ink); text(fb, 'SENIORS EXPECTING "SIR / MADAM":', 52, 42, C.silver, C.ink); const f = ss(0, 2, a30) * .87; fb.rect(52, 56, 216, 10, C.ink); fb.rect(53, 57, Math.round(214 * f), 8, C.orange); text(fb, Math.round(f * 100) + '%', 56, 70, C.yellow, C.ink); }
  if (ETY()) { card(fb, 24, 4, 272, 112, 'WORD ORIGINS'); [['SIR', '< SIRE < LATIN SENIOR: "OLDER"'], ['DOCTOR', '< LATIN DOCERE: "TO TEACH"'], ['MR', '< MISTER < MASTER'], ['MADAM', '< OLD FRENCH MA DAME: "MY LADY"'], ['RESIDENT', '< LATIN RESIDERE: "TO SIT BACK"']].forEach(([a, b], i) => { text(fb, a, 34, 26 + i * 15, C.yellow, C.ink); text(fb, b, 34 + 58, 26 + i * 15, C.white, C.ink); }); text(fb, 'NONE OF THEM MEANS "HIGHER".', 34, 100, C.cyan, C.ink); return { lut: LUT.full }; }
  if (a31 > 0 && RM()) { const l = layer(); person(l, 90, Y0 + 12, { kind: 'student', t, f: 1, mood: 'hope' }); person(l, 230, Y0 + 12, { kind: 'sr', t, f: -1 }); outline(l); fb.blit(l, 0, 0); win(fb, 96, 30, 128, 56, 'author'); ['SIR?', 'MADAM?', 'DOCTOR?', 'JUST THEIR NAME'].forEach((s2, i) => text(fb, s2, 114, 37 + i * 11, i === 3 ? C.lime : C.steel, C.night)); hand(fb, 102, 36 + 3 * 11, t, false); return { lut: LUT.full }; }
  if (a31 > 0) { const l = layer(); person(l, 90, Y0 + 12, { kind: 'student', t, f: 1, mood: 'flat' }); person(l, 230, Y0 + 12, { kind: 'sr', t, f: -1 }); outline(l); fb.blit(l, 0, 0); win(fb, 106, 30, 112, 52, 'author'); ['SIR?', 'MADAM?', 'DOCTOR?', 'JUST THEIR NAME?'].forEach((s, i) => text(fb, s, 124, 37 + i * 11, C.white, C.night)); hand(fb, 112, 36 + (Math.floor(a31 * 1.2) % 4) * 11, t, a31 % 1 > .5); }
  const regions = []; const mos = FLASH(fb, st, 'F8', st.L['28'].a + 1.2, 2.2, regions);
  return { lut: LUTX.g1, regions, mos };
}

// ———————— 8 FEAR / RESPECT: two identical rooms ————————
function sFear(fb, st) {
  const t = st.t, a33 = ph(st, '33'), a34 = ph(st, '34'), diverge = clamp((a33 - 1.5) / 3, 0, 1);
  const room = (x0, fear) => {
    const w = 160; fb.clip = [x0, 0, x0 + w, H];
    fb.gradV(x0, 0, w, Y0, [C.silver, C.steel]); floorTiles(fb, Y0, C.steel, C.slate, 130);
    fb.rect(x0 + 100, 20, 44, 30, C.ink); fb.rect(x0 + 102, 22, 40, 26, C.cyan);
    bench(fb, x0 + 22, Y0 + 12, 54); clock(fb, x0 + 70, 18, t * 2); plant(fb, x0 + 8, Y0 + 14, 1); ceilLight(fb, x0 + 30, 3, 30);
    const l = layer(); person(l, x0 + 46, Y0 + 12, { kind: 'intern', pose: 'sit', f: 1, t, mood: fear ? 'sad' : (a34 > 1.5 ? 'hope' : 'neutral') }); person(l, x0 + 112, Y0 + 10, { kind: 'prof', f: -1, t }); outline(l); fb.blit(l, 0, 0);
    if (fear) { if (diverge > .3) { text(fb, 'COST OF SPEAKING:', x0 + 10, 18, C.white, C.ink); fb.rect(x0 + 10, 30, 100, 7, C.ink); fb.rect(x0 + 11, 31, Math.round(98 * ss(.3, 1, diverge)), 5, C.red); text(fb, '???', x0 + 116, 29, C.orange, C.ink); } if (diverge > .6 && Math.floor(t * 1.3) % 2) bubble(fb, x0 + 46, Y0 - 38, '...', {}); }
    else { if (diverge > .5 && a34 > 1) bubble(fb, x0 + 46, Y0 - 38, 'BUT...', {}); if (diverge > .8) bubble(fb, x0 + 112, Y0 - 72, 'GO ON.', {}); }
    fb.clip = [0, 0, W, H];
  };
  room(0, true); room(160, false); fb.rect(159, 0, 2, 132, C.ink);
  ctext(fb, diverge > .2 ? 'FEAR' : '?', 80, 4, diverge > .2 ? C.white : C.silver, C.ink); ctext(fb, diverge > .2 ? 'RESPECT' : '?', 240, 4, diverge > .2 ? C.white : C.silver, C.ink);
  return { lut: LUT.full, lutB: LUTX.cold, pick: (x, y) => x < 160 && y < 132 && bayer8(x, y) < diverge };
}

// ———————— 9 THE BEDSIDE (the chair) ————————
function sBedside(fb, st) {
  const t = st.t, a35 = ph(st, '35'), a37 = ph(st, '37'), a38 = ph(st, '38'), sat = a37 > 2.6;
  wallFill(fb, Y0, C.silver, C.white); floorTiles(fb, Y0, C.silver, C.steel);
  windowPane(fb, 24, 24, 44, 32); windowPane(fb, 250, 24, 44, 32);
  clock(fb, 160, 16, t * 2); ceilLight(fb, 92); ceilLight(fb, 200); monitor(fb, 100, 36, t); locker(fb, 180, Y0 + 12, { flowers: true }); plant(fb, 308, Y0 + 14, 1);
  bed(fb, 130, Y0 + 8, {}); drip(fb, 122, Y0 + 8, t);
  const l = layer(); person(l, 150, Y0 - 2, { kind: 'patient', pose: 'sit', f: 1, t, arms: ['lap', 'lap'] }); outline(l); fb.blit(l, 0, 0);
  const chairY = Y0 + 16, drop = a37 > .3 ? clamp((a37 - .3) / .5, 0, 1) : 0, hx = sat ? 66 : Math.round(lerp(96, 66, ss(2.0, 2.6, a37)));
  if (a37 > 0.3) chair(fb, 66, Math.round(lerp(-20, chairY, eo(drop))), 1.7);
  crowd(fb, [{ kind: 'hero', x: hx, y: Y0 + 16, pose: a37 > 2.6 ? 'sit' : 'stand', f: 1, t, mood: sat ? 'hope' : 'neutral' }, { kind: 'intern', x: 108, y: Y0 + 22, f: 1, t }, { kind: 'sr', x: 206, y: Y0 + 14, f: -1, t }, { kind: 'jr', x: 224, y: Y0 + 20, f: -1, t }, { kind: 'prof', x: 244, y: Y0 + 12, f: -1, t }]);
  if (a35 > 0.6 && a37 < 0 && Math.floor(t * 1.2) % 2 === 0) bubble(fb, 150, Y0 - 44, '?', { fill: C.cyan });
  if (a37 > 0.3 && a37 < 3) { win(fb, 70, 8, 180, 17, 'ev'); ctext(fb, a37 < 1.4 ? 'Obtained FOLDING CHAIR!' : 'Doctors sat. Patients asked.', 160, 13, C.yellow, C.ink); }
  if (a37 > 3.4 && a38 < 0) { card(fb, 168, 6, 146, 60, 'TRIAL · 51 HOSPITALISTS'); text(fb, 'CHAIR NEAR BED', 176, 24, C.white, C.ink); fb.rect(176, 33, 130, 6, C.ink); fb.rect(177, 34, Math.round(128 * (38 / 60) * ss(3.4, 5, a37)), 4, C.cyan); text(fb, '38 OF 60', 244, 42, C.cyan, C.ink); text(fb, 'NO CHAIR', 176, 50, C.white, C.ink); fb.rect(222, 49, 84, 6, C.ink); fb.rect(223, 50, Math.round(82 * (5 / 65) * ss(3.4, 5, a37)), 4, C.orange); text(fb, '5 OF 65', 266, 56, C.orange, C.ink); }
  win(fb, 4, 4, 130, 20, 'author'); meter(fb, 10, 11, 118, 'STAND', sat ? clamp(.08 + (a37 - 2.6) / 2.5, 0, 1) : .08, C.lime, C.green);
  const flood = clamp((a37 - 2.2) / 2.2, 0, 1);
  const regions = []; const mos = FLASH(fb, st, 'F9', st.L['37'].a + .5, 2.4, regions);
  return { lut: LUTX.g3, lutB: LUT.full, pick: (x, y) => bayer8(x, y) < flood && x + y * .5 < flood * 520 + 5, regions, mos };
}

// ———————— 10 INDUCTION HALL ————————
function sInduct(fb, st) {
  const t = st.t, a39 = ph(st, '39'), a40 = ph(st, '40'), a42 = ph(st, '42');
  fb.gradV(0, 0, W, Y0, [C.cyan, C.silver]); floorTiles(fb, Y0, C.sand, C.tan);
  plant(fb, 12, Y0 + 14, 1.25); plant(fb, 308, Y0 + 14, 1.25); for (let i = 0; i < 16; i++) { fb.rect(10 + i * 20, 60 + Math.round(3 * Math.sin(i)), 8, 5, [C.red, C.yellow, C.cyan, C.lime][i % 4]); }
  fb.rect(20, 82, 280, 8, C.brown); fb.rect(20, 82, 280, 2, C.tan); fb.rect(30, 90, 4, 28, C.dbrown); fb.rect(286, 90, 4, 28, C.dbrown);
  const ks = ['hero', 'intern', 'sr', 'prof', 'student', 'jr'];
  crowd(fb, ks.map((k, i) => ({ kind: k, x: 40 + i * 48, y: Y0 + 13, f: i % 2 ? -1 : 1, t, mood: 'hope' })));
  const forms = ['DR SURNAME', 'PROF SURNAME', 'FIRST NAME', 'MS SURNAME', 'DR SURNAME', 'FIRST NAME'];
  ks.forEach((k, i) => { if (a39 > .3 + i * .5) { const x = 40 + i * 48; fb.rect(x - 23, 58, 46, 24, C.white); fb.rect(x - 23, 58, 46, 3, C.red); const pr = forms[i].split(' '); ctext(fb, pr[0], x, 64, C.ink, null); ctext(fb, pr[1] || '', x, 73, C.ink, null); } });
  if (a39 > 0 && a40 < 0) { win(fb, 70, 4, 180, 28, 'author'); ctext(fb, 'HOW WOULD YOU LIKE TO', 160, 9, C.white, C.night); ctext(fb, 'BE ADDRESSED?', 160, 19, C.yellow, C.night); }
  if (a40 > 0) { card(fb, 40, 2, 240, 54, 'SURVEY CARD · 410 JUNIOR DOCTORS'); text(fb, 'CONSULTANTS ON FIRST-NAME TERMS', 50, 20, C.white, C.ink); fb.rect(50, 28, 190, 5, C.ink); fb.rect(51, 29, Math.round(188 * .43 * ss(0, 2, a40)), 3, C.cyan); text(fb, '43%', 246, 26, C.cyan, C.ink); text(fb, 'SEEN AS MORE APPROACHABLE', 50, 36, C.white, C.ink); fb.rect(50, 44, 190, 5, C.ink); fb.rect(51, 45, Math.round(188 * .71 * ss(.5, 2.5, a40)), 3, C.lime); text(fb, '71%', 246, 42, C.lime, C.ink); }
  const regions = [];
  if (a42 > 0.4) { drawFootage(fb, 'F10', a42 - .4, 0, 0, W, 132, RAMPS.warm, true); regions.push({ x: 0, y: 0, w: W, h: 132, lut: LUT.full }); }
  return { lut: LUT.full, regions };
}

// ———————— 11 THE LONG LIST (what a chair cannot fix) ————————
function sLimit(fb, st) {
  const t = st.t, a43 = ph(st, '43'), a44 = ph(st, '44');
  fb.gradV(0, 0, W, Y0, [C.night, C.dslate]); floorTiles(fb, Y0, C.slate, C.dslate);
  const names = ['LOGBOOK', 'THESIS', 'ASSESSMENT', 'EXPOSURE', 'DUTIES'], keys = ['CLEAR SIGN-OFF', 'SAFE SUPERVISION', 'OPEN MARKING', 'FAIR EXPOSURE', 'WRITTEN DUTIES'];
  names.forEach((s, i) => {
    const x = 20 + i * 58, op = a44 > 1.2 + i * 1.7;
    fb.rect(x, 42, 46, 76, C.ink);
    if (!op) { fb.rect(x + 2, 44, 42, 72, C.brown); fb.rect(x + 4, 50, 38, 62, C.dbrown); fb.disc(x + 23, 80, 6, C.amber); fb.rect(x + 22, 82, 2, 3, C.ink); }
    else { fb.gradV(x + 2, 44, 42, 72, [C.yellow, C.orange]); ctext(fb, 'OPEN', x + 23, 74, C.ink, null); }
    ctext(fb, s, x + 23, 30, C.white, C.ink);
  });
  if (a43 > 1.5 && a44 < 0.6) { win(fb, 40, 4, 240, 17, 'crit'); ctext(fb, 'THE HIERARCHY SURVIVES THROUGH:', 160, 9, C.white, C.ink); }
  if (a44 > 0.6) { win(fb, 40, 4, 240, 17, 'ev'); ctext(fb, 'KEYS WE NEED', 160, 9, C.yellow, C.ink); const k = Math.min(5, Math.floor((a44 - 1.2) / 1.7) + 1); if (k > 0) { win(fb, 70, 24, 180, 15, 'ev'); ctext(fb, 'ITEM: ' + keys[k - 1], 160, 28, C.yellow, C.ink); } }
  const l = layer(); person(l, Math.round(20 + clamp(a43 / 8, 0, 1) * 220), Y0 + 8, { kind: 'hero', pose: 'walk' + (Math.floor(t * 8) % 4), f: 1, t }); outline(l); fb.blit(l, 0, 0);
  return { lut: a44 > 0 ? LUTX.g1 : LUTX.g3 };
}

// ———————— 12 SAVE ————————
function sSave(fb, st) {
  const t = st.t, a45 = ph(st, '45'), a46 = ph(st, '46'), end = st.dur;
  fb.gradV(0, 0, W, Y0, [C.night, C.navy, C.plum, C.crimson]); stars(fb, t, 50); fb.rect(0, Y0, W, 20, C.dslate);
  fb.rect(140, 40, 40, 80, C.ink); fb.rect(143, 43, 34, 77, C.dbrown); fb.rect(146, 46, 28, 30, C.dslate); fb.rect(146, 80, 28, 36, C.dslate); fb.disc(168, 82, 2, C.amber);
  const sitting = a46 > 1.2, l = layer();
  if (sitting) chair(fb, 120, Y0 + 8, 1);
  person(l, sitting ? 120 : 150, Y0 + 8, { kind: 'hero', pose: sitting ? 'sit' : 'stand', f: 1, t, mood: sitting ? 'hope' : 'flat' }); outline(l); fb.blit(l, 0, 0);
  if (a45 > 1 && a46 < 5) { win(fb, 214, 40, 98, 40, 'author'); ctext(fb, 'SAVE?', 262, 47, C.yellow, C.night); text(fb, 'YES', 244, 58, C.white, C.night); text(fb, 'NOT YET', 244, 68, C.white, C.night); hand(fb, 232, 58 + (a46 > 1.6 ? 0 : Math.round(10 * (Math.sin(a45 * 2) > 0 ? 1 : 0))), t, a46 < 0); }
  if (a46 > 3.0) { win(fb, 214, 90, 98, 24, 'author'); ctext(fb, 'SAVE COMPLETE', 262, 98, Math.floor(t * 6) % 4 === 0 ? C.white : C.yellow, C.night); }
  const fin = clamp((t - (end - 5.5)) / .8, 0, 1);
  if (fin > 0) { fb.rect(0, 0, W, H, C.ink); stars(fb, t, H); ctext(fb, 'STANDING', 160, 36, C.yellow, C.ink, 2); ctext(fb, 'based on', 160, 62, C.steel, C.ink); ctext(fb, '"The embodied language of hierarchy"', 160, 74, C.white, C.ink); ctext(fb, 'Before I Leave Medical College · Article 003', 160, 86, C.silver, C.ink); ctext(fb, 'Dr. Sidharth Narayanan · House Surgeon, GMC Kozhikode', 160, 100, C.silver, C.ink); ctext(fb, 'DRAFT CUT · PLACEHOLDER VOICE AND FOOTAGE', 160, 120, C.steel, C.ink); }
  return { lut: fin > 0 ? darken(LUT.full, 1 - fin) : LUT.full };
}

export const DRAW = { title: sTitle, ward: sWard, corridor: sCorridor, logbook: sLogbook, roster: sRoster, class: sClass, gate: sGate, cave: sCave, fear: sFear, bedside: sBedside, induct: sInduct, limit: sLimit, save: sSave };
