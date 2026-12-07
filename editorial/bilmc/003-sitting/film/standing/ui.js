// ui.js — dialog boxes in the series' colour code: author (navy) · critique (red) · evidence (blue card) · insight (white/black)
import { W, H, FB, C, T, bayer, clamp } from './px.js';
import { text, textW, wrap } from './font.js';
import { layer } from './sprites.js';

const SKINS = {
  author: { rim: C.silver, fill: [C.blue, C.navy, C.navy, C.night], tc: C.white, sh: C.night },
  crit:   { rim: C.red,    fill: [C.crimson, C.umber, C.umber, C.ink], tc: C.white, sh: C.ink },
  ev:     { rim: C.cyan,   fill: [C.navy, C.navy, C.night, C.night], tc: C.white, sh: C.ink },
  ink:    { rim: C.ink,    fill: [C.white, C.white, C.silver, C.silver], tc: C.ink, sh: null },
};
export function win(fb, x, y, w, h, skin = 'author') {
  const S = typeof skin === 'string' ? SKINS[skin] : skin;
  fb.rect(x + 2, y, w - 4, h, C.ink); fb.rect(x, y + 2, w, h - 4, C.ink); fb.rect(x + 1, y + 1, w - 2, h - 2, C.ink);
  fb.rect(x + 2, y + 1, w - 4, h - 2, C.white); fb.rect(x + 1, y + 2, w - 2, h - 4, C.white);
  fb.rect(x + 2, y + 2, w - 4, h - 4, S.rim);
  fb.gradV(x + 3, y + 3, w - 6, h - 6, S.fill);
}
export const SK = SKINS;

// —— 32×32 portraits ——
export function portrait(kind, mood = 'neutral', t = 0) {
  const p = layer();
  const R = (x, y, w, h, c) => p.rect(x, y, w, h, c);
  if (kind === 'senior') { // a role, not a person: a blank face and a "?" 
    R(6, 22, 20, 10, C.steel); R(4, 28, 24, 4, C.steel); p.disc(16, 14, 9, C.skin); R(7, 6, 18, 4, C.silver); R(8, 13, 16, 2, C.ink); R(15, 12, 2, 1, C.white);
    for (let i = 0; i < 3; i++) R(5 + i * 2, 29, 1, 3, C.amber);
    return p;
  }
  if (kind === 'jr') { R(6, 22, 20, 10, C.white); p.disc(16, 14, 9, C.tan); R(7, 6, 18, 3, C.night); R(15, 22, 2, 8, C.cyan); R(10, 13, 12, 1, C.tan); return p; }
  // hero
  R(5, 23, 22, 9, C.white); R(3, 28, 26, 4, C.white); R(22, 23, 5, 9, C.silver);
  R(13, 23, 6, 4, C.sand); R(11, 23, 1, 8, C.scarf); R(20, 23, 1, 8, C.scarf); R(11, 30, 10, 1, C.scarf);
  p.disc(16, 14, 9, C.skin); p.disc(16, 14, 9, C.skin);
  R(8, 4, 16, 3, C.dbrown); R(6, 6, 3, 6, C.dbrown); R(23, 6, 3, 6, C.dbrown); R(11, 7, 5, 2, C.dbrown); R(19, 7, 5, 1, C.dbrown); R(14, 5, 6, 2, C.skinS);
  const blink = Math.floor(t * 12) % 40 === 0;
  if (!blink) { R(11, 13, 3, 3, C.white); R(19, 13, 3, 3, C.white); R(12, 14, 2, 2, C.ink); R(20, 14, 2, 2, C.ink); }
  else { R(11, 15, 3, 1, C.ink); R(19, 15, 3, 1, C.ink); }
  if (mood === 'sad' || mood === 'tear') { R(11, 11, 3, 1, C.dbrown); R(19, 11, 3, 1, C.dbrown); R(14, 20, 5, 1, C.ink); R(13, 21, 1, 1, C.ink); R(19, 21, 1, 1, C.ink); }
  else if (mood === 'flat') { R(11, 11, 3, 1, C.dbrown); R(19, 11, 3, 1, C.dbrown); R(13, 20, 7, 1, C.ink); }
  else if (mood === 'hope') { R(11, 11, 3, 1, C.dbrown); R(19, 10, 3, 1, C.dbrown); R(13, 19, 7, 1, C.ink); R(12, 18, 1, 1, C.ink); R(20, 18, 1, 1, C.ink); }
  else { R(11, 11, 3, 1, C.dbrown); R(19, 11, 3, 1, C.dbrown); R(14, 20, 5, 1, C.ink); }
  if (mood === 'tear') { const k = Math.floor(t * 5) % 8; p.px(12, 17 + k, C.xc); p.px(12, 18 + k, C.xc); p.px(21, 17 + (k + 4) % 8, C.xc); p.px(21, 18 + (k + 4) % 8, C.xc); }
  return p;
}

// —— pages: split a voice line into pages of ≤ 3 wrapped lines, typed in proportion to length ——
const BOXW = 304, BOXH = 44, BX = 8, BY = 131;
export function paginate(s, hasPortrait = true) {
  const maxW = BX + BOXW - (hasPortrait ? BX + 5 + 32 + 7 : BX + 10) - 10 + 4;
  const lines = wrap(s, maxW), pages = [];
  for (let i = 0; i < lines.length; i += 3) pages.push(lines.slice(i, i + 3));
  return pages;
}
// dialog(fb, {skin, portrait, pages, t (seconds since line start), dur (voice length), hold})
export function dialog(fb, o) {
  const S = SKINS[o.skin || 'author'];
  win(fb, BX, BY, BOXW, BOXH, o.skin || 'author');
  let tx = BX + 12;
  if (o.portrait) {
    const px = BX + 6, py = BY + 6; fb.rect(px - 1, py - 1, 34, 34, C.ink); fb.gradV(px, py, 32, 32, o.skin === 'ink' ? [C.silver, C.steel] : o.skin === 'crit' ? [C.umber, C.ink] : [C.navy, C.night]);
    fb.blit(o.portrait, px, py); tx = px + 32 + 8;
  }
  const pages = o.pages, tot = pages.reduce((a, p) => a + p.join(' ').length, 0);
  const typeT = Math.max(.5, o.dur * .92);
  let acc = 0, done = false;
  for (let i = 0; i < pages.length; i++) {
    const len = pages[i].join(' ').length, a0 = acc / tot * typeT, a1 = (acc + len) / tot * typeT; acc += len;
    const last = i === pages.length - 1;
    if (o.t >= a0 && (o.t < a1 + (last ? 1e9 : 0) || last)) {
      const n = Math.floor(clamp((o.t - a0) / Math.max(.3, a1 - a0), 0, 1) * len + (o.t >= a1 ? 1 : 0));
      let used = 0;
      pages[i].forEach((ln, k) => { const vis = ln.slice(0, Math.max(0, n - used)); used += ln.length + 1; text(fb, vis, tx, BY + 7 + k * 12, S.tc, S.sh); });
      if (last && n >= len && Math.floor(o.t * 3) % 2 === 0) text(fb, '▼', BX + BOXW - 16, BY + BOXH - 13, S.tc);
      return { chars: n, page: i };
    }
  }
  return { chars: 0, page: 0 };
}
export function topMsg(fb, s, t, skin = 'author') {
  const w = Math.max(120, textW(s) + 24), x = Math.round((W - w) / 2);
  win(fb, x, 4, w, 17, skin); const n = Math.floor(t * 45); text(fb, s.slice(0, n), x + Math.round((w - textW(s)) / 2), 9, SKINS[skin].tc, SKINS[skin].sh);
}
const HAND_ROWS = ['.kk......', 'kwwk.....', 'kwwwkkkk.', 'kwwwwwwwk', 'kwwwwkkk.', 'kwwwwk...', '.kkkk....'];
export function hand(fb, x, y, t, bob = true) {
  const dx = bob && Math.floor(t * 4) % 2 ? 1 : 0;
  HAND_ROWS.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (r[i] !== '.') fb.px(x + dx + i, y + j, r[i] === 'k' ? C.ink : C.white); });
}
export function card(fb, x, y, w, h, title) { win(fb, x, y, w, h, 'ev'); text(fb, title, x + 8, y + 7, C.yellow, C.ink); fb.hline(x + 6, x + w - 7, y + 16, C.cyan); }
