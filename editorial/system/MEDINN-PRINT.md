# Medinn Print: the design language for Medinn proposals and event material

Used for Health Hack 2027, the 2027 plan ("Healthcare scene മാറ്റൽ"), the KSCSTE proposal, budgets, briefs, posters and Google Form headers. White with infused blue, soft bubbles, round number circles, clear tables.

It is **not** for the article series (*Before I Leave Medical College*): that uses `ledger.css`. Do not mix the two.

## Files
| Path | What it is |
|---|---|
| `system/medinn-print.css` | Tokens and every reusable block (below). Link it; don't copy it. |
| `system/render-print.js` | Renders any file: A4 to PDF + PNGs, posters to PNG, banners to PNG, with a fit check. |
| `system/qr.py` | Makes a QR code and checks that images decode. |
| `assets/logos/` | Medinn, TinkerSpace (TinkerHub), IEDC CMC, Government of Keralam, KSCSTE, Kerala Biotechnology Commission. |
| `templates/proposal.html` | 2-page A4 proposal: why, areas, who, outputs, schedule, budget, asks, QR. |
| `templates/posters.html` | Blue hero poster and white "how it works" poster, 1080 x 1350. |
| `templates/form-header.html` | 1600 x 400 Google Form header. |
| `templates/preview/` | What each template looks like rendered. |
| `healthhack/` | Finished examples: planning brochure, posters, budget, KSCSTE proposal, form header. |

## Start a new piece
```bash
mkdir editorial/<project>
cp editorial/templates/proposal.html editorial/<project>/<name>.html   # same depth, so ../system and ../assets still resolve
# edit the [bracketed] text, then:
NODE_PATH=$(npm root -g) node editorial/system/render-print.js editorial/<project>/<name>.html
```
Look at the PNGs before sending anything. Fit check: for pages, every number must be above 0 (it is the space left above the footer); for posters and banners, every number must be 0 (elements past the edge).

QR codes: `python3 editorial/system/qr.py make "<link>" editorial/<project>/img/qr.png`, then after rendering `python3 editorial/system/qr.py check <rendered.png>`. Use the clean public link (for Google Forms, the `/forms/d/e/.../viewform` link), never an edit link.

## Tokens
| Token | Value | Use |
|---|---|---|
| `--blue` | `#0149AB` | Medinn blue: accents, tags, number circles, dark cards, table headers |
| `--blue2` | `#0A5BD0` | Gradient partner (totals) |
| `--hi` | `#3D82F0` | Highlight in number-circle gradients |
| `--sky` | `#EAF1FD` | Card fill |
| `--sky2` | `#D6E4FB` | Bubbles, rings, dividers |
| `--ink` | `#0B1630` | Body text |
| `--mut` | `#55627F` | Secondary text |
| `--line` | `#D9E2F2` | Hairlines, box borders |
| `--onblue` | `#BFD3FF` | Small labels and second words on blue |

Type: **Bricolage** for headings, numbers and amounts; **Geist** for body; **Geist Mono** (uppercase, wide tracking) for kickers, tags, times and labels. Fonts are self-hosted at the repo root; the CSS loads them. For Malayalam, `plan2027/noto-ml.woff2` (Noto Sans Malayalam).

## Formats
- `.page`: A4, 13 mm / 14 mm margins, footer pinned to the bottom. Body text 10–11.6 px.
- `.poster` (white) and `.poster.blue`: 1080 x 1350 (Instagram 4:5), exported at 2x.
- `.banner`: 1600 x 400 Google Form header. Keep text away from the edges; phones crop.

## Blocks
| Class | Block |
|---|---|
| `.top` `.logos` `.tag` | Header row: partner logos joined by "×", a blue pill tag on the right |
| `.org` | Organiser band: government and council logos with a line of text (white on blue posters) |
| `.kick` `h1` `h1 span` `.lede` | Mono kicker, big title with a blue word, Bricolage lede |
| `h2 .dot` `.sec` | Section heading with a blue dot; standard section spacing |
| `.card` `.card.dark` | Sky card with a blue Bricolage title; dark variant for "what comes next" |
| `.box` `.box.dark` | Outlined box; dark variant for scoring or a highlight |
| `.g2` `.g3` `.g4` `.two` | Grids |
| `.stat` | Big number with a caption |
| `.chips` `.strip` | Pills; a blue strip with pills ("After the night: …") |
| `.rs` + `.row` (`.ph`, `.key`) | Run sheet: time, item, owner; blue phase bars; sky key rows |
| `.rs` + `.mini` | Compact two-column schedule |
| `.bt` (`.h`, `.s`) + `.total` | Budget table with subtotal rows, and the blue total bar |
| `.steps` + `.st` (`.key`, `.end`) | Numbered steps with dotted line (posters) |
| `.n` `.dot` | Number circle, dot |
| `.bub` `.soft` `.ring` `.glass` | Background bubbles (place 2–3 per page, off the corners) |
| `.qr` | White QR tile |
| `.foot` | Footer: name, Medinn, phone, email, site; page number in mono |
| `.z` | Put on every content block so it sits above the bubbles |

## Rules
- Footer on every page: **Dr. Sidharth Narayanan** · Medinn · +91 94005 13128 · medinnnetworking@gmail.com · medinn.in (the owner asked for these on Medinn material). Role line where needed: House Surgeon, GMC Kozhikode.
- Organisers and partners always get their real logos; ask for originals when the only copy is a screenshot.
- Blue carries emphasis; don't add other accent colours. One dark (blue) block per page is usually enough.
- Never invent numbers, quotes or claims. Mark estimates as estimates ("indicative").
- Wording: "MBBS" (not "the MBBS"); PoH is "connecting with" the 50 MVPs.
- Check that text fits (no wrapping dates, no clipped boxes) and that every QR decodes before you send.
