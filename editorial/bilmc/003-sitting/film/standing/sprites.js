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

// Individual looks: skin tone (+ its shade), hair colour/style, glasses, facial hair, scrubs colour under the coat, pen, lanyard, shoes.
// Anyone drawn with o.seed gets a different one; o.v overrides single fields. The author (hero) always has his own.
const SKIN = [[C.skin, C.skinS], [C.tan, C.skinS], [C.skinS, C.brown], [C.brown, C.dbrown], [C.dbrown, C.umber]];
const VAR = [
  { sk: 1, hc: C.night, hs: 'part', gl: 1, shirt: C.teal, pen: C.blue, id: C.cyan, shoe: C.ink },
  { sk: 0, hc: C.umber, hs: 'long', shirt: C.rose, pen: C.red, id: C.amber, shoe: C.dbrown },
  { sk: 2, hc: C.ink, hs: 'bun', shirt: C.green, pen: C.crimson, id: C.cyan, shoe: C.white },
  { sk: 3, hc: C.night, hs: 'curly', bd: 'stub', shirt: C.blue, pen: C.ink, id: C.lime, shoe: C.ink },
  { sk: 1, hc: C.dbrown, hs: 'pony', gl: 1, shirt: C.sand, pen: C.teal, id: C.pink, shoe: C.white },
  { sk: 2, hc: C.night, hs: 'short', bd: 'mous', shirt: C.teal, pen: C.red, id: C.cyan, shoe: C.dbrown },
  { sk: 0, hc: C.rust, hs: 'bob', shirt: C.plum, pen: C.blue, id: C.amber, shoe: C.ink },
  { sk: 4, hc: C.ink, hs: 'buzz', gl: 1, shirt: C.blue, pen: C.green, id: C.cyan, shoe: C.white },
  { sk: 1, hc: C.umber, hs: 'long', gl: 1, shirt: C.green, pen: C.navy, id: C.pink, shoe: C.dbrown },
  { sk: 3, hc: C.ink, hs: 'bald', bd: 'full', shirt: C.sand, pen: C.red, id: C.cyan, shoe: C.ink },
  { sk: 2, hc: C.dbrown, hs: 'curly', shirt: C.rose, pen: C.teal, id: C.lime, shoe: C.white },
  { sk: 0, hc: C.night, hs: 'part', bd: 'stub', shirt: C.teal, pen: C.blue, id: C.cyan, shoe: C.dbrown },
];
const HERO = { sk: 1, hc: C.dbrown, hs: 'tousle', shirt: C.teal, pen: C.blue, id: C.cyan, shoe: C.white };
const PROFV = [{ hs: 'part', gl: 1, bd: 'mous', sk: 0 }, { hs: 'bald', gl: 1, bd: 'none', sk: 1 }, { hs: 'bun', gl: 1, bd: 'none', sk: 2, hc: C.steel }, { hs: 'short', gl: 1, bd: 'full', sk: 0 }];

// person(l, x, y, o): feet at (x,y). o = {kind, f(+1/-1), pose, t, mood, tear, dy, seed, v}
export function person(l, x, y, o) {
  const K = KIND[o.kind || 'hero'], u = o.u ? o.u : K.u * 1.62, f = o.f || 1, t = o.t || 0, pose = o.pose || 'stand';
  const sit = pose === 'sit', slump = pose === 'slump' || pose === 'sitslump';
  const seed = (o.seed ?? 0) | 0;
  let v = o.kind === 'hero' ? { ...HERO } : { ...VAR[((seed % VAR.length) + VAR.length) % VAR.length] };
  if (o.kind === 'prof') Object.assign(v, PROFV[((seed % 4) + 4) % 4], { hc: PROFV[((seed % 4) + 4) % 4].hc || C.silver });
  if (o.kind === 'sr') { v.hc = seed % 3 === 0 ? C.slate : v.hc; }
  if (o.kind === 'patient') Object.assign(v, { hs: 'thin', hc: C.silver, bd: 'none', gl: 0, shirt: C.sand, sk: 2 });
  if (o.v) Object.assign(v, o.v);
  const sk = SKIN[v.sk][0], skS = SKIN[v.sk][1];
  const hc = v.hc;
  const R = (dx, dy, w, h, c) => {
    const X = f > 0 ? x + dx * u : x - (dx + w) * u;
    l.rect(Math.round(X), Math.round(y + (dy + (o.dy || 0)) * u), Math.max(1, Math.round(w * u)), Math.max(1, Math.round(h * u)), c);
  };
  const walk = pose.startsWith('walk') ? +pose.slice(4) : -1;
  const ache = o.ache ? (Math.floor(t * 6 + (o.seed || 0)) % 2) : 0;
  const body = sit ? 5 : 0, hd = slump ? 2 : 0;
  // legs + shoes
  if (sit) { R(-3, -6 + 0, 7, 2, K.trou); R(4, -6, 2, 6, K.trou); R(-3, -4, 2, 4, K.trou); R(5, -1, 3, 1, v.shoe); R(-4, -1, 2, 1, v.shoe); }
  else {
    const la = walk === 1 ? -1 : walk === 3 ? 1 : 0, lb = -la;
    R(-3.5, -7 + (la < 0 ? -1 : 0), 3, 7 + (la < 0 ? 1 : 0), K.trou); R(.5, -7 + (lb < 0 ? -1 : 0), 3, 7 + (lb < 0 ? 1 : 0), K.trou);
    R(-4, -1 + ache, 4, 1, v.shoe); R(0, -1, 4, 1, v.shoe);
    R(-3, -3, 1, 2, K.coatS === C.silver ? C.dslate : C.night);   // trouser crease
  }
  // torso (coat)
  const tb = -7, th = 11;
  const ty = tb - th + 1 + (sit ? 5 : 0);
  if (K.long) { R(-6, tb - th + 2 + (sit ? 5 : 0), 12, th + 4, K.coat); R(3, tb - th + 2 + (sit ? 5 : 0), 3, th + 4, K.coatS); }
  else { R(-5, ty, 10, th, K.coat); R(3, ty, 2, th, K.coatS); }
  // under-layer (scrubs / shirt), lapels, pocket, pen, hem line
  const under = K.long ? C.white : v.shirt;
  R(-1, ty, 3, 5, o.kind === 'patient' ? C.sand : under);
  R(-2, ty, 1, 3, K.coat === C.white ? C.silver : K.coatS); R(2, ty, 1, 3, K.coat === C.white ? C.silver : K.coatS);          // lapels
  if (!K.long && o.kind !== 'patient') { R(-4, ty + 5, 3, 1, K.coatS); R(-4, ty + 4, 1, 1, v.pen); R(-3, ty + 3, 1, 2, v.pen); }  // pocket + pen
  if (!K.long && o.kind !== 'patient' && !sit) R(0, ty + 6, 1, th - 6, K.coatS);                                                   // coat front seam
  if (K.steth) { R(-2, ty, 1, 6, C.scarf); R(2, ty, 1, 6, C.scarf); R(-2, ty + 6, 5, 1, C.scarf); R(0, ty + 7, 2, 2, C.scarfD); }
  else if (K.rank) { R(2, ty + 3, 2, 3, v.id); R(2, ty, 1, 3, C.slate); }                    // lanyard + ID card
  else if (o.kind === 'intern' || o.kind === 'student') { R(2, ty + 2, 2, 3, v.id); R(2, ty, 1, 2, C.slate); }
  if (K.rank >= 3) { R(-6, ty - 1, 3, 1, C.amber); R(4, ty - 1, 3, 1, C.amber); }  // epaulettes
  // arms
  const ay = ty + 1;
  const arm = (side, mode) => {
    const sx = side > 0 ? 5 : -7;
    if (mode === 'down') R(sx, ay, 2, 9, K.coatS), R(sx, ay + 9, 2, 2, sk);
    else if (mode === 'point') { R(5, ay, 10, 2, K.coatS); R(15, ay, 2, 2, sk); R(17, ay, 1, 1, sk); }
    else if (mode === 'up') { R(sx, ay - 6, 2, 8, K.coatS); R(sx, ay - 8, 2, 2, sk); }
    else if (mode === 'hold') { R(sx, ay, 2, 5, K.coatS); R(sx + (side > 0 ? 0 : 0), ay + 4, 6 * side > 0 ? 6 : 2, 2, K.coatS); }
    else if (mode === 'lap') { R(sx, ay, 2, 6, K.coatS); R(sx + (side > 0 ? 0 : 0), ay + 6, 5, 2, K.coatS); R(sx + 4, ay + 6, 1, 2, sk); }
    else if (mode === 'face') { R(sx, ay, 2, 4, K.coatS); R(-1, ay - 6, 3, 3, sk); }
    if (K.rank && mode === 'down') for (let i = 0; i < K.rank; i++) R(sx, ay + 5 - i * 2, 2, 1, C.amber);
  };
  const A = o.arms || (pose === 'point' ? ['down', 'point'] : pose === 'cheer' ? ['up', 'up'] : sit ? ['lap', 'lap'] : pose === 'hold' ? ['hold', 'hold'] : pose === 'face' ? ['down', 'face'] : ['down', 'down']);
  arm(-1, A[0]); arm(1, A[1]);
  // head
  const hy = ty - 5 + hd, hr = 4.5 * u;
  const cx = x + (slump ? f * 1 : 0), cy = y + (hy - 1 + (o.dy || 0)) * u;
  const X = Math.round(cx), Yc = Math.round(cy), HR = Math.round(hr);
  R(-1, ty - 3 + hd, 3, 3, skS);                                     // neck
  if (v.hs === 'long' || v.hs === 'pony' || v.hs === 'bob') {       // hair behind the head and shoulders
    const back = v.hs === 'long' ? 11 : v.hs === 'bob' ? 6 : 8;
    l.rect(X - HR - (f > 0 ? 1 : 0), Yc - 2, 3, back, hc); if (v.hs !== 'pony') l.rect(X + HR - 2 + (f > 0 ? 0 : 1), Yc - 2, 3, back, hc);
    if (v.hs === 'pony') l.rect(X - f * (HR + 1), Yc, 2, 8 + Math.floor(t * 3 % 2), hc);
  }
  l.disc(X, Yc, HR, sk);
  l.px(X - f * (HR - 1), Yc + 1, skS); l.px(X - f * (HR - 1), Yc + 2, skS);                              // ear
  for (let j = 0; j < 3; j++) l.px(X - f * (HR - 2 - (j > 1 ? 1 : 0)), Yc + 1 + j, skS);               // shaded side of the face
  // hair
  const top = Yc - HR;
  const cap = (n, ext = 0) => { for (let j = 0; j < n; j++) { const hw = Math.floor(Math.sqrt(Math.max(0, HR * HR - (HR - j - .5) ** 2))) + ext; l.hline(X - hw, X + hw, top + j, hc); } };
  switch (v.hs) {
    case 'bald': l.px(X + f, top + 1, C.white); l.px(X + f * 2, top + 1, C.silver); break;
    case 'buzz': cap(2); break;
    case 'part': cap(3); for (let j = 0; j < 3; j++) l.px(X + f * (HR - 1), top + 2 + j, hc); l.px(X - f, top, C.white); break;
    case 'tousle': cap(3); l.px(X, top - 1, hc); l.px(X + f * 2, top - 1, hc); l.px(X - f * 2, top - 1, hc); l.px(X + f * (HR - 1), top + 3, hc); l.px(X + f * (HR - 1), top + 4, hc); l.px(X + f, top + 3, hc); break;
    case 'curly': cap(4, 1); for (let i = -5; i <= 5; i += 2) l.px(X + i, top - 1, hc); l.px(X - 5, top + 3, hc); l.px(X + 5, top + 3, hc); break;
    case 'bun': cap(3); l.disc(X - f * 1, top - 2, 3, hc); l.px(X - f * 1, top - 3, C.dslate); break;
    case 'long': cap(3); l.px(X + f * (HR - 1), top + 3, hc); break;
    case 'bob': cap(3); l.px(X + f * (HR - 1), top + 3, hc); l.px(X + f * (HR - 1), top + 4, hc); break;
    case 'pony': cap(3); l.px(X + f * (HR - 1), top + 3, hc); break;
    case 'thin': for (let i = -3; i <= 3; i += 2) l.px(X + i, top + 1, hc); l.px(X - f * (HR - 1), Yc, hc); break;
    default: cap(3);
  }
  // face
  const ex = f * 1.6 * u;
  const EX = Math.round(cx + ex);
  if (K.face === 'eyes') {
    const blink = Math.floor(t * 12 + (o.seed || 0) * 3) % 40 === 0;
    const sad = o.mood === 'sad' || o.tear, hope = o.mood === 'hope', flat = o.mood === 'flat';
    if (!blink) { l.px(EX - 1, Yc, C.ink); l.px(EX - 1, Yc + 1, C.ink); l.px(EX + 2, Yc, C.ink); l.px(EX + 2, Yc + 1, C.ink); l.px(EX - 2, Yc + 1, C.white); l.px(EX + 3, Yc + 1, C.white); }
    else { l.hline(EX - 1, EX, Yc + 1, C.ink); l.hline(EX + 2, EX + 3, Yc + 1, C.ink); }
    // brows
    const bc = v.hs === 'bald' ? skS : hc;
    l.px(EX - 2, Yc - 2 + (sad ? 1 : 0), bc); l.px(EX - 1, Yc - 2, bc); l.px(EX + 2, Yc - 2, bc); l.px(EX + 3, Yc - 2 + (sad ? 1 : 0), bc);
    if (sad) l.px(EX + 1, Yc - 3, bc);
    l.px(EX + 1, Yc + 2, skS);                                                                                                 // nose
    const my = Yc + 4;
    if (sad) { l.hline(EX, EX + 2, my + 1, C.ink); l.px(EX - 1, my + 2, C.ink); l.px(EX + 3, my + 2, C.ink); }
    else if (flat) l.hline(EX, EX + 2, my, C.ink);
    else if (hope) { l.hline(EX, EX + 2, my, C.crimson); l.px(EX - 1, my - 1, C.crimson); l.px(EX + 3, my - 1, C.crimson); l.px(EX - 2, Yc + 3, C.pink); l.px(EX + 4, Yc + 3, C.pink); }
    else { l.hline(EX, EX + 2, my, skS === C.skinS ? C.brown : C.dbrown); }
    if (sad || o.tear) { l.px(EX + 3, Yc + 2, C.cyan); }
  }
  if (v.bd === 'stub') { for (let i = -2; i <= 3; i++) if ((i + Yc) % 2) l.px(EX + i, Yc + 5, skS === C.skinS ? C.dbrown : C.umber); l.px(EX, Yc + 6, C.umber); }
  if (v.bd === 'full') { l.rect(EX - 3, Yc + 3, 8, 3, hc); l.rect(EX - 2, Yc + 6, 6, 1, hc); if (K.face === 'eyes') l.hline(EX, EX + 2, Yc + 4, skS); }
  if (v.bd === 'mous') l.hline(EX - 1, EX + 3, Yc + 3, hc);
  if (v.gl || K.glasses) {      // glasses: two square rims + bridge
    const gc = o.kind === 'prof' ? C.amber : C.ink;
    for (const gx of [EX - 3, EX + 1]) { l.hline(gx, gx + 2, Yc - 1, gc); l.hline(gx, gx + 2, Yc + 2, gc); l.px(gx, Yc, gc); l.px(gx + 2, Yc, gc); l.px(gx, Yc + 1, gc); l.px(gx + 2, Yc + 1, gc); }
    l.px(EX, Yc, gc); l.px(EX - 1 + (f > 0 ? 3 : 0), Yc, gc);
    if (K.face !== 'eyes') { l.px(EX - 2, Yc, C.white); l.px(EX + 2, Yc, C.white); }
  }
  if (o.kind === 'hero') { l.px(X, Yc - HR + 2, C.dbrown); }
  if (o.tear) { const k = Math.floor(t * 5) % 6; for (let i = 0; i < 2; i++) l.px(EX + (i ? 3 : -1), Yc + 2 + ((k + i * 3) % 6), C.xc); }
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

// ———— set dressing: small props that make a room feel lived-in ————
export function ceilLight(fb, x, y = 3, w = 34) { fb.rect(x - 2, 0, 1, y, C.steel); fb.rect(x + w + 1, 0, 1, y, C.steel); fb.rect(x, y, w, 4, C.silver); fb.rect(x + 1, y + 1, w - 2, 2, C.white); fb.rect(x, y + 4, w, 1, C.slate); }
export function clock(fb, x, y, t = 0) { fb.disc(x, y, 8, C.ink); fb.disc(x, y, 7, C.white); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; fb.px(Math.round(x + Math.sin(a) * 6), Math.round(y - Math.cos(a) * 6), C.slate); } const am = t / 40, ah = t / 480; fb.line(x, y, Math.round(x + Math.sin(am) * 6), Math.round(y - Math.cos(am) * 6), C.ink); fb.line(x, y, Math.round(x + Math.sin(ah + 3) * 4), Math.round(y - Math.cos(ah + 3) * 4), C.crimson); fb.px(x, y, C.ink); }
export function board(fb, x, y, w, h, o = {}) {       // notice board with pinned sheets
  fb.rect(x - 2, y - 2, w + 4, h + 4, C.dbrown); fb.rect(x, y, w, h, o.cork || C.tan);
  for (let i = 0; i < Math.floor(w / 14); i++) { const sx = x + 3 + i * 14 + (hash(i, 7) * 3 | 0), sy = y + 3 + (hash(i, 8) * 6 | 0), sh = Math.min(h - 8, 14 + (hash(i, 9) * 8 | 0)); fb.rect(sx, sy, 10, sh, i % 3 === 2 ? C.sand : C.white); fb.px(sx + 4, sy, C.red); for (let r = 0; r < Math.floor((sh - 4) / 3); r++) fb.hline(sx + 2, sx + 7 - (r % 2), sy + 3 + r * 3, C.steel); }
}
export function plant(fb, x, y, s = 1) { fb.rect(x - 4 * s, y - 8 * s, 8 * s, 8 * s, C.rust); fb.rect(x - 4 * s, y - 8 * s, 8 * s, 2, C.clay); for (let i = -2; i <= 2; i++) { fb.line(x, y - 8 * s, x + i * 4 * s, y - 20 * s + Math.abs(i) * 3, C.green); fb.disc(x + i * 4 * s, y - 20 * s + Math.abs(i) * 3, 3 * s, C.dgreen); fb.px(x + i * 4 * s - 1, y - 21 * s + Math.abs(i) * 3, C.lime); } }
export function curtain(fb, x, y0, w, h, col = C.teal, col2 = C.green) { fb.rect(x, y0, w, 2, C.steel); for (let i = 0; i < w; i += 3) { fb.rect(x + i, y0 + 2, 2, h, i % 6 ? col : col2); fb.rect(x + i + 2, y0 + 2, 1, h, C.dgreen); } for (let i = 0; i < w; i += 6) fb.px(x + i, y0, C.white); }
export function monitor(fb, x, y, t = 0, col = C.lime) { fb.rect(x, y, 34, 24, C.ink); fb.rect(x + 2, y + 2, 30, 20, C.night); let py = y + 12; for (let i = 0; i < 30; i++) { const ph = (i + Math.floor(t * 14)) % 15; const v = ph === 6 ? -7 : ph === 7 ? 5 : ph === 8 ? -2 : 0; const ny = y + 12 + v; fb.px(x + 2 + i, ny, col); py = ny; } fb.rect(x + 14, y + 24, 6, 3, C.steel); fb.rect(x + 10, y + 27, 14, 2, C.slate); text(fb, '72', x + 4, y + 3, C.yellow, null); }
export function locker(fb, x, y, o = {}) { fb.rect(x, y - 22, 20, 22, C.sand); fb.rect(x, y - 22, 20, 2, C.tan); fb.hline(x, x + 19, y - 11, C.tan); fb.rect(x + 8, y - 17, 4, 1, C.brown); fb.rect(x + 8, y - 6, 4, 1, C.brown); fb.rect(x + 1, y, 2, 3, C.dbrown); fb.rect(x + 17, y, 2, 3, C.dbrown);
  fb.rect(x + 2, y - 31, 6, 9, C.cyan); fb.rect(x + 3, y - 30, 4, 7, C.white); fb.rect(x + 3, y - 33, 4, 2, C.silver);       // water jug
  if (o.flowers) { fb.rect(x + 12, y - 28, 5, 6, C.xc); fb.rect(x + 13, y - 29, 3, 1, C.white); for (let i = 0; i < 4; i++) { fb.line(x + 14, y - 28, x + 11 + i * 2, y - 38 + (i % 2) * 3, C.green); fb.disc(x + 11 + i * 2, y - 38 + (i % 2) * 3, 2, [C.pink, C.yellow, C.hot, C.orange][i]); } } }
export function exitSign(fb, x, y) { fb.rect(x - 14, y, 28, 9, C.ink); fb.rect(x - 13, y + 1, 26, 7, C.dgreen); text(fb, 'EXIT', x - 9, y + 2, C.white, null); }
export function sanitizer(fb, x, y) { fb.rect(x - 1, y - 24, 8, 12, C.white); fb.rect(x - 1, y - 24, 8, 2, C.steel); fb.rect(x + 1, y - 20, 4, 6, C.cyan); fb.rect(x + 2, y - 12, 2, 4, C.slate); fb.rect(x - 2, y - 26, 10, 2, C.slate); fb.rect(x + 7, y - 24, 2, 3, C.slate); }
export function shelf(fb, x, y, w, rows = 2, kind = 'books') { for (let r = 0; r < rows; r++) { const yy = y + r * 18; fb.rect(x, yy + 16, w, 2, C.dbrown); fb.rect(x, yy, 2, 18, C.dbrown); fb.rect(x + w - 2, yy, 2, 18, C.dbrown);
  let bx = x + 3; for (let i = 0; bx < x + w - 6; i++) { const bw = 3 + (hash(i, r + 31) * 3 | 0), bh = 10 + (hash(i, r + 41) * 6 | 0); if (kind === 'jars' && r === 1) { fb.rect(bx, yy + 16 - 9, 6, 9, C.silver); fb.rect(bx + 1, yy + 16 - 8, 4, 7, [C.rose, C.sand, C.cyan][i % 3]); bx += 8; } else { fb.rect(bx, yy + 16 - bh, bw, bh, [C.crimson, C.navy, C.green, C.amber, C.plum, C.teal][(i + r * 2) % 6]); fb.px(bx + 1, yy + 16 - bh + 2, C.white); bx += bw + 1; } } } }
export function desk(fb, x, y, w) { fb.rect(x, y - 9, w, 3, C.brown); fb.hline(x, x + w - 1, y - 9, C.tan); fb.rect(x + 2, y - 6, 2, 6, C.dbrown); fb.rect(x + w - 4, y - 6, 2, 6, C.dbrown); }
export function banner(fb, x, y, w, s) { fb.rect(x, y, w, 12, C.red); fb.rect(x, y, w, 1, C.hot); fb.rect(x, y + 11, w, 1, C.crimson); text(fb, s, Math.round(x + w / 2 - textW(s) / 2), y + 3, C.white, null); for (let i = 0; i < w; i += 8) { fb.rect(x + i, y + 12, 4, 2, C.crimson); } }
export function skeleton(fb, x, y) { fb.rect(x - 1, y - 40, 2, 34, C.sand); fb.disc(x, y - 42, 5, C.white); fb.rect(x - 2, y - 43, 2, 2, C.ink); fb.rect(x + 1, y - 43, 2, 2, C.ink); for (let i = 0; i < 5; i++) fb.hline(x - 6 + i, x + 6 - i, y - 36 + i * 3, C.white); fb.rect(x - 5, y - 16, 10, 3, C.white); fb.line(x - 3, y - 14, x - 6, y - 2, C.white); fb.line(x + 3, y - 14, x + 6, y - 2, C.white); fb.rect(x - 8, y - 6, 16, 3, C.dbrown); }
