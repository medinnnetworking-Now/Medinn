// sprites.js — characters, props and small UI bits for STANDING (original art, drawn with rects/discs; a 1-px ink outline is added per layer)
import { W, H, FB, C, T, bayer, hash, clamp, sprFromRows } from './px.js';
import { text, textW } from './font.js';

export const layer = () => { const l = new FB(); l.clear(T); return l; };
export function outline(l, col = C.ink) {
  const { w, h, d } = l, s = d.slice();
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const i = y * w + x; if (s[i] !== T) continue;
    if ((x > 0 && s[i - 1] !== T) || (x < w - 1 && s[i + 1] !== T) || (y > 0 && s[i - w] !== T) || (y < h - 1 && s[i + w] !== T)) d[i] = col;
  }
}

// KINDS: role → look. rank = number of gold sleeve bars. face: 'none' (a role, not a person) or 'eyes'
export const KIND = {
  hero:   { u: 1,    coat: C.white, coatS: C.silver, trou: C.dslate, hair: C.dbrown, skin: C.skin, face: 'eyes', rank: 0, steth: true },
  intern: { u: .96,  coat: C.white, coatS: C.silver, trou: C.slate, hair: C.night, skin: C.tan, face: 'eyes', rank: 0 },
  student:{ u: .92,  coat: C.silver, coatS: C.steel, trou: C.slate, hair: C.umber, skin: C.skin, face: 'eyes', rank: 0 },
  jr:     { u: 1.04, coat: C.white, coatS: C.silver, trou: C.dslate, hair: C.night, skin: C.tan, face: 'none', rank: 1 },
  sr:     { u: 1.15, coat: C.white, coatS: C.silver, trou: C.night, hair: C.umber, skin: C.skin, face: 'none', rank: 2 },
  prof:   { u: 1.38, coat: C.steel, coatS: C.slate, trou: C.ink, hair: C.silver, skin: C.skin, face: 'none', rank: 3, glasses: true, long: true },
  patient:{ u: 1,    coat: C.sand, coatS: C.tan, trou: C.tan, hair: C.steel, skin: C.skinS, face: 'eyes', rank: 0 },
};

// person(l, x, y, o): feet at (x,y). o = {kind, f(+1/-1), pose, t, mood, tear, dy}
export function person(l, x, y, o) {
  const K = KIND[o.kind || 'hero'], u = o.u ? o.u : K.u * 1.45, f = o.f || 1, t = o.t || 0, pose = o.pose || 'stand';
  const sit = pose === 'sit', slump = pose === 'slump' || pose === 'sitslump';
  const R = (dx, dy, w, h, c) => {
    const X = f > 0 ? x + dx * u : x - (dx + w) * u;
    l.rect(Math.round(X), Math.round(y + (dy + (o.dy || 0)) * u), Math.max(1, Math.round(w * u)), Math.max(1, Math.round(h * u)), c);
  };
  const walk = pose.startsWith('walk') ? +pose.slice(4) : -1;
  const ache = o.ache ? (Math.floor(t * 6 + (o.seed || 0)) % 2) : 0;
  const body = sit ? 5 : 0, hd = slump ? 2 : 0;
  // legs
  if (sit) { R(-3, -6 + 0, 7, 2, K.trou); R(4, -6, 2, 6, K.trou); R(-3, -4, 2, 4, K.trou); R(5, -1, 3, 1, C.dbrown); }
  else {
    const la = walk === 1 ? -1 : walk === 3 ? 1 : 0, lb = -la;
    R(-3.5, -7 + (la < 0 ? -1 : 0), 3, 7 + (la < 0 ? 1 : 0), K.trou); R(.5, -7 + (lb < 0 ? -1 : 0), 3, 7 + (lb < 0 ? 1 : 0), K.trou);
    R(-4, -1 + ache, 4, 1, C.dbrown); R(0, -1, 4, 1, C.dbrown);
  }
  // torso (coat)
  const tb = body ? -7 : -7, th = 11;
  if (K.long) { R(-6, tb - th + 2 + (sit ? 5 : 0), 12, th + 4, K.coat); R(3, tb - th + 2 + (sit ? 5 : 0), 3, th + 4, K.coatS); }
  else { R(-5, tb - th + 1 + (sit ? 5 : 0), 10, th, K.coat); R(3, tb - th + 1 + (sit ? 5 : 0), 2, th, K.coatS); }
  const ty = tb - th + 1 + (sit ? 5 : 0);
  R(-1, ty, 3, 5, C.sand); // shirt V
  if (K.steth) { R(-2, ty, 1, 6, C.scarf); R(2, ty, 1, 6, C.scarf); R(-2, ty + 6, 5, 1, C.scarf); R(0, ty + 7, 2, 2, C.scarfD); }
  else if (K.rank) { R(2, ty + 3, 2, 3, C.cyan); }               // id card
  if (K.rank >= 3) { R(-6, ty - 1, 3, 1, C.amber); R(4, ty - 1, 3, 1, C.amber); }  // epaulettes
  // arms
  const ay = ty + 1;
  const arm = (side, mode) => {
    const sx = side > 0 ? 5 : -7;
    if (mode === 'down') R(sx, ay, 2, 9, K.coatS), R(sx, ay + 9, 2, 2, K.skin);
    else if (mode === 'point') { R(5, ay, 10, 2, K.coatS); R(15, ay, 2, 2, K.skin); }
    else if (mode === 'up') { R(sx, ay - 6, 2, 8, K.coatS); R(sx, ay - 8, 2, 2, K.skin); }
    else if (mode === 'hold') { R(sx, ay, 2, 5, K.coatS); R(sx + (side > 0 ? 0 : 0), ay + 4, 6 * side > 0 ? 6 : 2, 2, K.coatS); }
    else if (mode === 'lap') { R(sx, ay, 2, 6, K.coatS); R(sx + (side > 0 ? 0 : 0), ay + 6, 5, 2, K.coatS); }
    else if (mode === 'face') { R(sx, ay, 2, 4, K.coatS); R(-1, ay - 6, 3, 3, K.skin); }
    if (K.rank && mode === 'down') for (let i = 0; i < K.rank; i++) R(sx, ay + 5 - i * 2, 2, 1, C.amber);
  };
  const A = o.arms || (pose === 'point' ? ['down', 'point'] : pose === 'cheer' ? ['up', 'up'] : sit ? ['lap', 'lap'] : pose === 'hold' ? ['hold', 'hold'] : pose === 'face' ? ['down', 'face'] : ['down', 'down']);
  arm(-1, A[0]); arm(1, A[1]);
  // head
  const hy = ty - 5 + hd, hr = 4.5 * u;
  const cx = x + (slump ? f * 1 : 0), cy = y + (hy - 1 + (o.dy || 0)) * u;
  l.disc(Math.round(cx), Math.round(cy), Math.round(hr), K.skin);
  // hair
  for (let i = -4; i <= 4; i++) { const hh = (o.kind === 'hero') ? (Math.abs(i) > 2 ? 2 : 0) : (3 - (Math.abs(i) > 3 ? 1 : 0)); for (let j = 0; j < hh; j++) l.px(Math.round(cx + i * u), Math.round(cy - hr + j + (o.kind === 'hero' ? 1 : 0)), K.hair); }
  if (o.kind === 'hero') { l.px(Math.round(cx), Math.round(cy - hr + 1), C.skinS); }   // a little shine on the crown
  // face
  const ex = f * 1.6 * u;
  if (K.face === 'eyes') {
    const blink = Math.floor(t * 12 + (o.seed || 0) * 3) % 40 === 0;
    if (!blink) { l.px(Math.round(cx + ex - 1), Math.round(cy), C.ink); l.px(Math.round(cx + ex + 2), Math.round(cy), C.ink); }
    if (o.mood === 'sad' || o.tear) { l.px(Math.round(cx + ex + 1), Math.round(cy + 2), C.ink); l.px(Math.round(cx + ex), Math.round(cy + 3), C.ink); l.px(Math.round(cx + ex + 2), Math.round(cy + 3), C.ink); }
    else if (o.mood === 'flat') l.hline(Math.round(cx + ex), Math.round(cx + ex + 2), Math.round(cy + 2), C.ink);
  } else if (K.glasses) { l.hline(Math.round(cx + ex - 2), Math.round(cx + ex + 3), Math.round(cy), C.ink); l.px(Math.round(cx + ex), Math.round(cy - 1), C.white); }
  if (o.tear) { const k = Math.floor(t * 5) % 6; for (let i = 0; i < 2; i++) l.px(Math.round(cx + ex + (i ? 2 : -1)), Math.round(cy + 2 + ((k + i * 3) % 6)), C.xc); }
}

// speech bubble with tail (kind: '!' | 'sir' | 'q' | text)
export function bubble(fb, x, y, s, o = {}) {
  const w = textW(s) + 8, h = 13, bx = Math.round(x - w / 2), by = Math.round(y - h);
  const fill = o.fill ?? C.white, tc = o.col ?? C.ink;
  fb.rect(bx + 1, by, w - 2, h, C.ink); fb.rect(bx, by + 1, w, h - 2, C.ink);
  fb.rect(bx + 1, by + 1, w - 2, h - 2, fill);
  fb.rect(Math.round(x) - 1, by + h, 4, 1, C.ink); fb.rect(Math.round(x), by + h - 1, 2, 1, fill); fb.px(Math.round(x), by + h + 1, C.ink);
  text(fb, s, bx + 4, by + 3, tc, null);
}
// trainer-class tag under/over a person
export function tag(fb, x, y, s, col = C.amber) { const w = textW(s) + 6; fb.rect(Math.round(x - w / 2), y, w, 9, C.ink); text(fb, s, Math.round(x - w / 2) + 3, y + 1, col, null); }

// folding chair — protected blue (the thread through the film)
export function chair(fb, x, y, s = 1) {
  const c = C.xb, hi = C.xc, dk = C.xd, R = (dx, dy, w, h, col) => fb.rect(Math.round(x + dx * s), Math.round(y + dy * s), Math.max(1, Math.round(w * s)), Math.max(1, Math.round(h * s)), col);
  R(-7, -20, 2, 20, dk); R(-7, -20, 2, 10, c); R(-7, -20, 10, 2, hi); R(-6, -10, 13, 3, c); R(-6, -10, 13, 1, hi);
  fb.line(Math.round(x - 5 * s), Math.round(y - 7 * s), Math.round(x + 5 * s), Math.round(y), dk); fb.line(Math.round(x + 5 * s), Math.round(y - 7 * s), Math.round(x - 5 * s), Math.round(y), dk);
  R(-6, -7, 2, 7, dk); R(5, -7, 2, 7, dk); R(-7, 0, 15, 1, C.ink);
}
export function bench(fb, x, y, w) { fb.rect(x, y - 10, w, 3, C.brown); fb.hline(x, x + w - 1, y - 10, C.tan); fb.rect(x + 2, y - 7, 2, 7, C.dbrown); fb.rect(x + w - 4, y - 7, 2, 7, C.dbrown); }
export function bed(fb, x, y, o = {}) {
  fb.rect(x, y - 8, 56, 3, C.steel); fb.rect(x + 1, y - 5, 2, 5, C.slate); fb.rect(x + 53, y - 5, 2, 5, C.slate);
  fb.rect(x + 2, y - 14, 52, 6, C.white); fb.hline(x + 2, x + 53, y - 9, C.silver);
  fb.rect(x + 2, y - 18, 11, 4, C.white); fb.hline(x + 2, x + 12, y - 15, C.silver);
  fb.rect(x + 18, y - 14, 36, 6, C.teal); fb.hline(x + 18, x + 53, y - 14, C.green);
  fb.rect(x - 1, y - 24, 2, 17, C.steel); fb.rect(x + 55, y - 18, 2, 11, C.steel);
  if (o.patient === 'lie') { fb.disc(x + 8, y - 17, 4, C.skinS); fb.px(x + 9, y - 18, C.ink); fb.px(x + 11, y - 18, C.ink); }
}
export function drip(fb, x, y, t) { fb.rect(x, y - 30, 1, 30, C.steel); fb.rect(x - 2, y - 30, 5, 1, C.steel); fb.rect(x - 3, y - 40, 7, 10, C.cyan); fb.rect(x - 2, y - 39, 5, 8, C.silver); fb.px(x, y - 29 + Math.floor(t * 3) % 4, C.cyan); }
export function door(fb, x, y, open = 0, w = 22, h = 40) {
  fb.rect(x - 2, y - h - 2, w + 4, h + 2, C.dbrown); fb.rect(x, y - h, w, h, C.ink);
  const dw = Math.round(w * (1 - open * .85));
  fb.rect(x, y - h, dw, h, C.brown); fb.rect(x + 2, y - h + 3, dw - 4, 14, C.dbrown); fb.rect(x + 2, y - h + 20, dw - 4, 15, C.dbrown); fb.rect(x + dw - 4, y - h / 2, 2, 3, C.amber);
}
export function windowPane(fb, x, y, w, h, c1 = C.cyan, c2 = C.blue) { fb.rect(x - 1, y - 1, w + 2, h + 2, C.ink); fb.gradV(x, y, w, h, [c1, c2]); fb.rect(x + (w >> 1), y, 1, h, C.ink); fb.rect(x, y + (h >> 1), w, 1, C.ink); }
export function floorTiles(fb, y0, a = C.silver, b = C.steel, y1 = 132) { for (let y = y0; y < y1; y++) for (let x = 0; x < W; x++) fb.px(x, y, ((x >> 4) + ((y - y0) >> 3)) & 1 ? a : b); fb.hline(0, W - 1, y0, C.slate); }
export function wallFill(fb, y1, c1 = C.steel, c2 = C.silver) { fb.gradV(0, 0, W, y1, [c2, c1]); fb.hline(0, W - 1, y1, C.slate); fb.rect(0, y1 - 14, W, 2, C.slate); }
export function logbook(fb, x, y, w, h, tt, o = {}) {
  fb.rect(x - 2, y - 2, w + 4, h + 4, C.dbrown);
  fb.rect(x, y, w / 2 - 1, h, C.sand); fb.rect(x + w / 2 + 1, y, w / 2 - 1, h, C.sand); fb.rect(x + w / 2 - 1, y, 2, h, C.tan);
  for (let r = 0; r < Math.floor((h - 10) / 6); r++) { const yy = y + 8 + r * 6; fb.hline(x + 4, x + w / 2 - 6, yy, C.tan); fb.hline(x + w / 2 + 5, x + w - 5, yy, C.tan); }
}
export function meter(fb, x, y, w, label, f, c1, c2, win) {
  text(fb, label, x, y - 1, C.white, C.night);
  const bx = x + textW(label) + 5, bw = w - textW(label) - 6;
  fb.rect(bx - 1, y - 1, bw + 2, 8, C.ink); fb.rect(bx, y, bw, 6, C.night);
  const fw = Math.round(bw * clamp(f, 0, 1)); fb.rect(bx, y, fw, 3, c1); fb.rect(bx, y + 3, fw, 3, c2);
}

// nearest-neighbour enlargement of a sprite/portrait layer (for close-ups)
export function scaleBlit(fb, src, dx, dy, k) { for (let y = 0; y < src.h; y++) for (let x = 0; x < src.w; x++) { const v = src.d[y * src.w + x]; if (v !== T) fb.rect(dx + x * k, dy + y * k, k, k, v); } }
