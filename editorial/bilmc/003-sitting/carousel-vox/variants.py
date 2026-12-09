# Look variants for the BILMC 003 carousel. Same 4 slides in 3 aesthetics.
# A = full-bleed film (clip is the background, marker annotations), B = line-drawn paper (ink illustrations),
# C = bold colour fields (giant type, doodles, rounded clip frames).
import math, random
random.seed(7)
Y = '#FFE14D'

def circle(cx, cy, rx, ry, col='#fff', w=7, turns=1.12):
    pts = []
    n = 60
    for i in range(int(n * turns) + 1):
        a = (i / n) * 2 * math.pi - math.pi / 2
        j = 1 + random.uniform(-.018, .018) + (i / n) * .035
        pts.append(f'{cx + rx * j * math.cos(a):.0f},{cy + ry * j * math.sin(a):.0f}')
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def under(x1, x2, y, col='#fff', w=8):
    p = ' '.join(f'{x1 + (x2 - x1) * i / 12:.0f},{y + random.uniform(-4, 4) + (6 if i % 2 else 0):.0f}' for i in range(13))
    return f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def arrow(x1, y1, x2, y2, bend=-80, col='#fff', w=7):
    mx, my = (x1 + x2) / 2 + bend, (y1 + y2) / 2 + bend / 2
    ang = math.atan2(y2 - my, x2 - mx)
    h1 = (x2 - 30 * math.cos(ang - .45), y2 - 30 * math.sin(ang - .45)); h2 = (x2 - 30 * math.cos(ang + .45), y2 - 30 * math.sin(ang + .45))
    return (f'<path d="M{x1},{y1} Q{mx},{my} {x2},{y2}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polyline points="{h1[0]:.0f},{h1[1]:.0f} {x2},{y2} {h2[0]:.0f},{h2[1]:.0f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
def star(x, y, r=26, col=Y, w=6):
    return ''.join(f'<line x1="{x}" y1="{y}" x2="{x + r * math.cos(a):.0f}" y2="{y + r * math.sin(a):.0f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
def person(x, y, h, ink='#111', coat='#fff', ring=None, tall=False):
    r = h * .085; hy = y - h + r
    sh = y - h * .78
    return (f'<g stroke="{ink}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
            f'<line x1="{x - h * .07}" y1="{y}" x2="{x - h * .08}" y2="{y - h * .42}"/><line x1="{x + h * .07}" y1="{y}" x2="{x + h * .08}" y2="{y - h * .42}"/>'
            f'<path d="M{x - h * .15},{sh} L{x + h * .15},{sh} L{x + h * .19},{y - h * .38} L{x - h * .19},{y - h * .38} Z" fill="{coat}"/>'
            f'<line x1="{x - h * .15}" y1="{sh + 8}" x2="{x - h * .2}" y2="{y - h * .5}"/><line x1="{x + h * .15}" y1="{sh + 8}" x2="{x + h * .2}" y2="{y - h * .5}"/>'
            f'<circle cx="{x}" cy="{hy}" r="{r}" fill="{coat}"/></g>')
def ward(ink, coat, paper, col, y=1000, x0=120):
    s = person(250, y, 330, ink, coat) + person(380, y + 20, 300, ink, coat) + person(520, y, 310, ink, coat) + person(660, y + 20, 290, ink, coat)
    s += person(800, y, 320, ink, coat) + person(930, y + 30, 300, ink, coat)
    s += f'<g stroke="{ink}" stroke-width="5" fill="{paper}"><rect x="{x0}" y="{y + 20}" width="840" height="70" rx="10"/></g>'
    return s

def page(inner, bg, cls=''):
    return f'<section class="s {cls}" style="background:{bg}">{inner}</section>'
def svg(inner): return f'<svg class="d" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
def lt(text): return f'<div class="lt">{text}</div>'
tag = lambda t, bg, fg='#fff': f'<span class="chip" style="background:{bg};color:{fg}">{t}</span>'

A, B, C = [], [], []
# ---------- A: full-bleed film ----------
def aSlide(still, svgs, html, dim='.35', tint=None):
    ov = f'<div class="ov" style="background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,{dim}) 40%,rgba(0,0,0,.8))"></div>'
    ti = f'<div class="ov" style="background:{tint};mix-blend-mode:multiply"></div>' if tint else ''
    return page(f'<img class="bg" src="stills/{still}.png">{ti}{ov}{svg(svgs)}{html}', '#000', 'a')
A.append(aSlide('doctor-in-the-house',
  circle(540, 1030, 230, 78, Y, 7) + arrow(850, 880, 760, 1010, 60, Y),
  '<div class="abs a" style="top:110px;left:70px;right:70px"><span class="mono">BEFORE I LEAVE MEDICAL COLLEGE · 003</span>'
  '<h1>Sir. Madam.<br>Doctor Sir.<br><span class="hl">Doctor Ma’am.</span></h1></div>'
  '<div class="abs a" style="left:300px;top:1000px;font-size:46px;font-family:Fraunces;font-style:italic">“…10, <b>sir</b>.”</div>'
  '<div class="abs a" style="left:70px;bottom:120px;right:70px"><p class="big">What are we really saying?</p><span class="mono">▶ DOCTOR IN THE HOUSE · UK · 1954 · SWIPE →</span></div>', '.2'))
A.append(aSlide('doctor-in-the-house-2',
  arrow(300, 340, 360, 640, -60, Y),
  '<div class="abs a" style="top:110px;left:70px;right:70px"><span class="mono">WHERE IT BEGAN</span><h2>I stood for over<br><span class="hl">2 h 30 min</span><br>on a ward round.</h2></div>'
  '<div class="abs a" style="left:70px;right:70px;bottom:130px"><p class="mid">Nobody around me was inclined to sit down. My discomfort was not entirely about standing.</p>'
  '<p class="mid"><span class="hl2">I had stumbled upon something much larger.</span></p></div>', '.5'))
A.append(aSlide('er-carter-benton',
  circle(300, 620, 270, 170, Y, 8) + star(640, 470) + star(700, 520, 18),
  '<div class="abs a" style="top:110px;left:70px;right:70px"><span class="mono">IT REPRODUCES</span></div>'
  '<div class="abs a" style="left:70px;top:300px"><div class="stat">87%</div></div>'
  '<div class="abs a" style="left:70px;right:70px;bottom:130px"><p class="big">of seniors expected juniors to say <span class="hl">“Sir” or “Madam”.</span></p><span class="mono">240 STUDENTS · SOUTH INDIAN MEDICAL COLLEGE · NALLAPU 2013</span></div>', '.62', 'rgba(10,71,194,.55)'))
A.append(aSlide('this-is-going-to-hurt',
  circle(560, 640, 160, 160, '#fff', 7) + under(70, 560, 1010, Y),
  '<div class="abs a" style="top:110px;left:70px;right:70px"><span class="mono">NOT ONLY MEDICINE</span><h2>Mathur panchayat<br>dropped <span class="hl">“Sir”</span> and <span class="hl">“Madam”.</span></h2></div>'
  '<div class="abs a" style="left:70px;right:70px;bottom:130px"><p class="mid"><b>31 Aug 2021 · Palakkad · unanimous.</b> Three more followed. In 2023 and 2025, orders pulled the other way.</p><span class="mono">▶ THIS IS GOING TO HURT · BBC · ILLUSTRATION, NOT EVIDENCE</span></div>', '.5'))
# ---------- B: line-drawn paper ----------
PAPER = '#F5F0E6'
def bSlide(svgs, html):
    grid = ''.join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#e3dccd" stroke-width="2"/>' for y in range(60, 1350, 60)) + ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="1350" stroke="#e3dccd" stroke-width="2"/>' for x in range(60, 1080, 60))
    return page(svg(grid + svgs) + html, PAPER, 'b')
B.append(bSlide(
  ward('#111', '#fff', PAPER, '#111', 1180)[:0] + person(300, 1090, 380, '#111', '#fff') + person(470, 1110, 340, '#111', '#fff') + person(640, 1090, 360, '#111', '#fff') + circle(540, 340, 460, 190, '#E10600', 7) + arrow(880, 800, 800, 960, 70, '#0A47C2'),
  '<div class="abs b" style="top:110px;left:70px;right:70px"><span class="mono">BEFORE I LEAVE MEDICAL COLLEGE · 003</span></div>'
  '<div class="abs b" style="top:230px;left:120px;right:120px;text-align:center"><h1>Sir. Madam.<br>Doctor Sir.<br><span class="hlr">Doctor Ma’am.</span></h1></div>'
  '<div class="clipf" style="left:330px;top:700px;width:420px;transform:rotate(-3deg)"><img src="stills/doctor-in-the-house.png"><i>DOCTOR IN THE HOUSE · UK · 1954</i></div>'
  '<div class="abs b" style="left:860px;top:760px;width:180px;font-family:Fraunces;font-style:italic;font-size:30px;line-height:1.1;color:#0A47C2">“…10, <b>sir</b>.”<br>a 1954 answer</div>'))
B.append(bSlide(
  ward('#111', '#fff', PAPER, '#111', 900) + circle(380, 920, 70, 70, '#E10600', 6) + arrow(300, 560, 340, 700, 70, '#E10600') +
  f'<g stroke="#111" stroke-width="6" fill="#fff"><circle cx="880" cy="320" r="150"/></g><line x1="880" y1="320" x2="880" y2="230" stroke="#111" stroke-width="8" stroke-linecap="round"/><line x1="880" y1="320" x2="950" y2="360" stroke="#E10600" stroke-width="8" stroke-linecap="round"/>' + star(880, 150, 20, '#111'),
  '<div class="abs b" style="top:110px;left:70px;right:360px"><span class="mono">WHERE IT BEGAN</span><h2>I remember <span class="hlr">standing</span> for over <u>two and a half hours</u> on a ward round.</h2></div>'
  '<div class="abs b" style="left:70px;right:70px;bottom:120px"><p class="mid">Residents, interns and students stood around, participating, attempting to answer. <b>Nobody seemed inclined to sit down.</b></p></div>'
  '<div class="abs b" style="left:790px;top:480px;font-family:JetBrains Mono;font-size:26px;font-weight:700">2:30:00</div>'))
B.append(bSlide(
  ''.join(person(100 + i * 78, 1150, 150, '#111', '#fff' if i != 6 else '#E10600') for i in range(12)) + circle(540, 640, 400, 190, '#E10600', 8) + star(150, 330, 22, '#111') + star(940, 360, 22, '#111'),
  '<div class="abs b" style="top:110px;left:70px;right:70px"><span class="mono">IT REPRODUCES ITSELF</span></div>'
  '<div class="abs b" style="left:0;right:0;top:480px;text-align:center"><div class="stat" style="color:#E10600">87%</div></div>'
  '<div class="abs b" style="left:110px;right:110px;top:880px;text-align:center"><p class="mid">of seniors expected juniors to say <span class="hl">“Sir” or “Madam”</span></p><span class="mono" style="color:#0A47C2">240 STUDENTS · NALLAPU 2013</span></div>'))
B.append(bSlide(
  '<path d="M200,560 C300,420 420,470 520,420 C640,380 760,470 820,560 C860,700 740,820 640,900 C520,980 380,940 300,860 C220,780 150,680 200,560 Z" fill="#fff" stroke="#111" stroke-width="6"/>'
  '<path d="M540,500 C500,500 480,540 500,580 L540,650 L580,580 C600,540 580,500 540,500 Z" fill="#E10600" stroke="#111" stroke-width="6"/><circle cx="540" cy="552" r="14" fill="#fff"/>'
  + circle(540, 560, 90, 90, '#0A47C2', 6) + arrow(860, 440, 640, 540, -60, '#0A47C2') + arrow(180, 980, 440, 800, 80, '#E10600') + star(150, 470, 20, '#111'),
  '<div class="abs b" style="top:110px;left:70px;right:70px"><span class="mono">NOT ONLY MEDICINE</span><h2>An office in Palakkad <span class="hlb">dropped “Sir”.</span></h2></div>'
  '<div class="abs b" style="left:700px;top:380px;font-family:Fraunces;font-style:italic;font-size:30px;line-height:1.1;color:#0A47C2;width:300px">Mathur panchayat<br><b>31 Aug 2021</b></div>'
  '<div class="abs b" style="left:50px;top:985px;width:420px;font-family:Fraunces;font-style:italic;font-size:30px;line-height:1.1;color:#E10600">then a 2023 school order and a 2025 “Honourable” circular pulled the other way</div>'
  '<div class="abs b" style="left:70px;right:70px;bottom:120px"><p class="mid">Administrative offices keep the habit. Some have started asking why. <b>It is not a medical problem alone.</b></p></div>'))
# ---------- C: bold colour fields ----------
def cSlide(bg, svgs, html): return page(svg(svgs) + html, bg, 'c')
dots = lambda col, op=.18: ''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}" opacity="{op}"/>' for x in range(40, 1080, 60) for y in range(40, 1350, 60))
C.append(cSlide('#E10600', dots('#000', .22) + circle(180, 260, 130, 60, Y, 8) + star(930, 250, 30) + arrow(250, 1080, 420, 900, -70, '#fff'),
  '<div class="abs c" style="top:90px;left:70px"><span class="chip" style="background:#000;color:#fff">BILMC · 003</span></div>'
  '<div class="abs c" style="top:190px;left:70px;right:70px"><h1 class="giant">SIR.<br>MADAM.<br>DOCTOR<br>SIR.</h1></div>'
  '<div class="clipf r" style="right:50px;top:720px;width:540px;transform:rotate(4deg)"><img src="stills/doctor-in-the-house.png"><i>▶ DOCTOR IN THE HOUSE · UK · 1954</i></div>'
  '<div class="abs c" style="left:70px;bottom:110px;width:420px"><p class="big">What are we really saying?</p></div>'))
C.append(cSlide('#0B0B0B', dots('#fff', .09) + ward('#fff', '#0B0B0B', '#0B0B0B', '#fff', 1100) + circle(540, 380, 440, 220, Y, 8) + arrow(900, 760, 860, 900, 60, Y),
  '<div class="abs c" style="top:90px;left:70px"><span class="chip" style="background:#E10600">WHERE IT BEGAN</span></div>'
  '<div class="abs c" style="top:200px;left:70px;right:70px;text-align:center"><div class="stat" style="font-size:300px;line-height:.9">2:30</div><p class="big" style="margin-top:6px">hours standing on one ward round</p></div>'
  '<div class="abs c" style="left:70px;right:70px;bottom:90px"><p class="mid" style="color:#ddd">Nobody seemed inclined to sit down. <span class="hl">I had stumbled upon something much larger.</span></p></div>'))
C.append(cSlide('#0A47C2', dots('#fff', .14) + circle(540, 560, 430, 250, Y, 9) + star(160, 260, 28) + star(930, 300, 28) + under(130, 950, 1040, '#fff'),
  '<div class="abs c" style="top:90px;left:70px"><span class="chip" style="background:#fff;color:#0A47C2">IT REPRODUCES</span></div>'
  '<div class="abs c" style="left:0;right:0;top:360px;text-align:center"><div class="stat" style="font-size:430px;line-height:1">87%</div></div>'
  '<div class="abs c" style="left:70px;right:70px;bottom:120px"><p class="big">of seniors expected juniors to say “Sir” or “Madam”.</p><span class="mono">240 STUDENTS · SOUTH INDIAN MEDICAL COLLEGE · NALLAPU 2013</span></div>'))
C.append(cSlide('#FFE14D', dots('#000', .12) + circle(545, 565, 350, 110, '#E10600', 9) + arrow(900, 300, 760, 460, -60, '#000') + star(150, 300, 26, '#000'),
  '<div class="abs c k" style="top:90px;left:70px"><span class="chip" style="background:#000;color:#fff">NOT ONLY MEDICINE</span></div>'
  '<div class="abs c k" style="top:190px;left:70px;right:70px"><h2 style="font-size:100px">Mathur panchayat,<br>Palakkad, 2021.</h2></div>'
  '<div class="abs c k" style="left:0;right:0;top:480px;text-align:center"><div class="stat" style="font-size:150px;color:#000;line-height:1">NO “SIR”</div></div>'
  '<div class="clipf r" style="left:70px;bottom:110px;width:440px;transform:rotate(-3deg)"><img src="stills/this-is-going-to-hurt.png"><i>ILLUSTRATION · NOT EVIDENCE</i></div>'
  '<div class="abs c k" style="right:70px;bottom:130px;width:440px"><p class="mid" style="color:#000">Unanimous. Three more followed. Then 2023 and 2025 pulled the other way: <b>contested.</b></p></div>'))

CSS = '''
body{background:#888}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter,sans-serif}
.d,.ov,.bg{position:absolute;inset:0;width:100%;height:100%}.bg{object-fit:cover}
.abs{position:absolute}
.mono{font-family:"JetBrains Mono",monospace;font-size:21px;font-weight:700;letter-spacing:.08em}
h1,h2,.big,.mid,.stat{font-family:Fraunces,Georgia,serif;margin:0}
h1{font-size:128px;line-height:.98;font-weight:700;margin-top:24px}h2{font-size:84px;line-height:1.02;font-weight:700;margin-top:24px}
.big{font-size:56px;line-height:1.08;font-weight:600}.mid{font-size:38px;line-height:1.28;font-weight:400;margin-bottom:14px}
.stat{font-size:340px;line-height:.9;font-weight:800;letter-spacing:-.03em}
.a{color:#fff}.a .mono{color:#fff;opacity:.9}.hl{background:linear-gradient(transparent 10%,#FFE14D 10%,#FFE14D 90%,transparent 90%);color:#000;padding:0 .1em;-webkit-box-decoration-break:clone}
.hl2{background:#FFE14D;color:#000;padding:2px 10px;-webkit-box-decoration-break:clone}
.hlr{background:linear-gradient(transparent 55%,rgba(225,6,0,.32) 55%);}.hlb{background:linear-gradient(transparent 55%,rgba(10,71,194,.28) 55%)}
.b{color:#111}.b h1,.b h2{color:#111}.b u{text-decoration:none;background:linear-gradient(transparent 62%,#FFE14D 62%)}
.chip{font-family:"JetBrains Mono",monospace;font-weight:700;font-size:22px;letter-spacing:.08em;padding:8px 16px;border-radius:40px;display:inline-block}
.c{color:#fff}.c.k{color:#000}.giant{font-size:190px;line-height:.9;letter-spacing:-.02em;font-weight:800}
.c .stat{color:#fff}.c .hl{box-decoration-break:clone}
.clipf{position:absolute;background:#fff;padding:10px 10px 34px;box-shadow:8px 10px 0 rgba(0,0,0,.85)}.clipf img{width:100%;display:block}.clipf i{position:absolute;left:12px;bottom:8px;font-family:"JetBrains Mono",monospace;font-size:14px;font-style:normal;font-weight:700;color:#111;letter-spacing:.05em}
.clipf.r{border-radius:22px;border:6px solid #000;padding:0 0 34px;overflow:hidden}.clipf.r i{color:#fff;background:#000;left:0;bottom:0;padding:6px 14px;width:100%}.clipf.r img{border-radius:0}
'''
secs = [('A', A), ('B', B), ('C', C)]
body = ''.join(''.join(s) for _, s in secs)
open('variants.html', 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../../../system/ledger.css"><style>{CSS}</style></head><body>{body}</body></html>')
print(len(A) + len(B) + len(C))
