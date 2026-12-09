# Vox-style animated carousel for Article 003. 20 slides. Each slide is an HTML page whose animations are seeked by Playwright.
import os, math
here = os.path.dirname(os.path.abspath(__file__))
URL = 'medinn.in/bilmc/language-of-hierarchy'

def person(x, y, h, ink='#fff', coat='none', w=5):
    r = h * .085; hy = y - h + r; sh = y - h * .78
    return (f'<g stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            f'<line x1="{x - h*.07}" y1="{y}" x2="{x - h*.08}" y2="{y - h*.42}"/><line x1="{x + h*.07}" y1="{y}" x2="{x + h*.08}" y2="{y - h*.42}"/>'
            f'<path d="M{x - h*.15},{sh} L{x + h*.15},{sh} L{x + h*.19},{y - h*.38} L{x - h*.19},{y - h*.38} Z" fill="{coat}"/>'
            f'<line x1="{x - h*.15}" y1="{sh + 8}" x2="{x - h*.2}" y2="{y - h*.5}"/><line x1="{x + h*.15}" y1="{sh + 8}" x2="{x + h*.2}" y2="{y - h*.5}"/>'
            f'<circle cx="{x}" cy="{hy}" r="{r}" fill="{coat}"/></g>')

def circle_path(cx, cy, rx, ry, turns=1.1):
    pts = []
    n = 50
    for i in range(int(n * turns) + 1):
        a = (i / n) * 2 * math.pi - math.pi / 2
        j = 1 + (i / n) * .03 + (0.012 if i % 7 == 0 else 0)
        pts.append(f'{cx + rx*j*math.cos(a):.0f},{cy + ry*j*math.sin(a):.0f}')
    return 'M' + ' L'.join(pts)

S = []  # (dur, theme, body, kind)
def slide(dur, theme, body, kind='M'): S.append((dur, theme, body, kind))

# 1  cold open: a colonial remnant? (own illustration)
CR = '#F4E8CE'
cols = ''.join(f'<path pathLength="1" class="a draw" style="--d:{1.1 + i*.18:.2f}s;--t:.7s" d="M{210 + i*108},430 L{210 + i*108},215 M{244 + i*108},430 L{244 + i*108},215 M{204 + i*108},215 L{250 + i*108},215 M{204 + i*108},430 L{250 + i*108},430"/>' for i in range(6))
figs1 = ''.join(f'<g class="a rise" style="--d:{3.2 + i*.2:.2f}s">{person(300 + i*80, 478, 120, CR, '#17110C')}</g>' for i in range(5))
figs1 += '<g class="a rise" style="--d:4.4s">' + person(760, 478, 170, '#FF4A3D', '#17110C') + '</g>'
slide(9, 'ink', f"""
<div class="abs" style="left:0;right:0;top:0;bottom:0;background:#17110C"></div>
<div class="top"><span>BEFORE I LEAVE MEDICAL COLLEGE · 003</span><span>@@N@@</span></div>
<div class="abs" style="left:60px;top:105px;right:60px;color:{CR}">
 <div class="h a slam" style="--d:.2s;font-size:122px">SIR. MADAM.</div>
 <div class="h a rise" style="--d:.9s;font-size:54px;margin-top:14px;line-height:1.08;letter-spacing:-.025em">How much of a <span class="hl" style="--d:1.4s;--t:.6s">colonial past</span> do we keep, even in a medical clinical system <span class="hl" style="--d:2.2s;--t:.6s">built on evidence?</span></div></div>
<svg class="abs" style="left:120px;top:490px" width="840" height="455" viewBox="60 20 960 520" fill="none" stroke="{CR}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
 <path pathLength="1" class="a draw" style="--d:.5s;--t:.6s" d="M120,500 L920,500 M150,478 L890,478 M180,455 L860,455"/>
 {cols}
 <path pathLength="1" class="a draw" style="--d:2.2s;--t:.7s" d="M180,215 L900,215 L900,185 L180,185 Z"/>
 <path pathLength="1" class="a draw" style="--d:2.7s;--t:.8s" d="M165,185 L540,62 L915,185 Z"/>
 <circle class="a pop" style="--d:3.2s" cx="540" cy="135" r="22"/>
 {figs1}
</svg>
<div class="abs a fade" style="--d:1.2s;left:60px;top:955px;font:700 17px 'JetBrains Mono';letter-spacing:.08em;color:{CR};opacity:.7">ILLUSTRATION · A COLONIAL-ERA MEDICAL COLLEGE, IMAGINED</div>
<svg class="abs" style="left:60px;top:1000px" width="960" height="120" viewBox="0 0 960 120" stroke="{CR}" stroke-width="5" fill="none"><path pathLength="1" class="a draw" style="--d:4.8s;--t:1.6s" d="M20,30 L940,30"/>
 <g class="a pop" style="--d:5s"><circle cx="40" cy="30" r="13" fill="{CR}"/></g><g class="a pop" style="--d:5.8s"><circle cx="500" cy="30" r="13" fill="{CR}"/></g><g class="a pop" style="--d:6.5s"><circle cx="920" cy="30" r="13" fill="#FF4A3D" stroke="#FF4A3D"/></g></svg>
<div class="abs a fade" style="--d:5.1s;left:60px;top:1055px;color:{CR};font:800 24px Inter;width:300px">1835<br><span style="font-weight:500;font-size:21px">Calcutta &amp; Madras medical colleges</span></div>
<div class="abs a fade" style="--d:5.9s;left:420px;top:1055px;color:{CR};font:800 24px Inter;width:240px;text-align:center">1947<br><span style="font-weight:500;font-size:21px">Independence</span></div>
<div class="abs a fade" style="--d:6.6s;right:60px;top:1055px;color:{CR};font:800 24px Inter;width:300px;text-align:right">2021<br><span style="font-weight:500;font-size:21px">Mathur panchayat drops “Sir” and “Madam”</span></div>
<div class="abs a rise" style="--d:7.2s;left:60px;right:60px;top:1175px;color:{CR};font:700 27px/1.25 Inter">The article’s question: what did we retain, what did we reinforce, and what did we never question?</div>
""", 'M')

# 2  standing
figs = ''.join(f'<g class="a rise" style="--d:{.5 + i*.28:.2f}s">{person(120 + i*150, 330, 250, "#fff")}</g>' for i in range(6))
figs += '<g class="a rise" style="--d:2.3s">' + person(870, 340, 340, '#FF4A3D') + '</g>'
slide(7.5, 'ink', f'''
<div class="in">
 <div class="mono a fade" style="--d:.1s;font-size:21px;opacity:.75">WHERE IT BEGAN</div>
 <h1 class="a rise" style="--d:.2s;font-size:84px;margin-top:20px">I remember standing for over <span class="hl" style="--d:1.4s">two and a half hours</span> on a ward round.</h1>
 <div class="mono a fade" data-clock="9000" data-d="1.0" data-t="4.6" style="--d:.9s;font-size:176px;font-weight:800;letter-spacing:-.05em;margin-top:34px;color:#FF4A3D;line-height:1">0:00:00</div>
 <svg class="abs" style="left:-10px;top:560px" width="1000" height="380" viewBox="0 0 1000 380">{figs}</svg>
 <div class="t abs a rise" style="--d:3.6s;left:0;right:0;bottom:30px;font-size:33px">Residents, interns and students stood around, participating, attempting to answer. <b>Nobody seemed inclined to sit down.</b></div>
 <div class="src abs a fade" style="--d:4.8s;left:0;bottom:-8px">I do not wish to generalise this to every ward round or department.</div>
</div>''')

# 3  the turn: layers
layers = ['How we address', 'Who signs the logbook', 'Who approves the thesis', 'Who controls assessment', 'Who gets the surgical exposure']
lay = ''.join(f'<div class="a drop cut" style="--d:{2.2 + i*.45:.2f}s;--t:.5s;margin-top:-6px;padding:14px 22px;font:800 30px Inter;transform:translateX({(i%2)*26-13}px);position:relative;z-index:{i}">{t}</div>' for i, t in enumerate(layers))
slide(8, 'paper', f'''
<div class="in">
 <h1 class="a rise" style="font-size:66px">My discomfort was not entirely about standing.</h1>
 <div class="t a rise" style="--d:.9s;margin-top:30px;font-size:46px;font-weight:800;line-height:1.1;letter-spacing:-.02em"><span class="hl" style="--d:1.2s">I had stumbled upon something much larger:</span></div>
 <div class="t a fade" style="--d:1.7s;margin-top:20px;font-size:34px">the many layers of hierarchy within medical education.</div>
 <div style="margin-top:34px;width:760px">{lay}</div>
</div>''')

# 4  nobody
words = ['OBSERVATION', 'CORRECTION', 'REPRIMAND', 'REPETITION']
tg = ''.join(f'<div class="a stamp" style="--d:{1.3 + i*.55:.2f}s;--r:{(-4,3,-2,4)[i]}deg;margin:0 0 20px {i%2*70}px"><span class="tag">{w}</span></div>' for i, w in enumerate(words))
slide(7, 'red', f'''
<div class="in">
 <h1 class="a slam" style="font-size:112px;color:#fff">Nobody gives us a written instruction.</h1>
 <div class="t a fade" style="--d:1s;margin:34px 0 28px;font-size:36px;color:#fff">Nobody announces that a professor’s arrival requires everyone to stand. It is learnt through</div>
 {tg}
 <div class="t a rise" style="--d:3.9s;font-size:40px;font-weight:700;color:#fff">until the behaviour becomes automatic and we stop asking why.</div>
</div>''')

# 5  hierarchy entangled
def braid():
    a = 'M40,120 ' + ' '.join(f'C{40+i*120+40},{120-60} {40+i*120+80},{120+60} {40+i*120+120},120' for i in range(8))
    b = 'M40,120 ' + ' '.join(f'C{40+i*120+40},{120+60} {40+i*120+80},{120-60} {40+i*120+120},120' for i in range(8))
    return (f'<path pathLength="1" class="a draw" style="--d:.8s;--t:2.4s" d="{a}" stroke="#0B0B0B" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path pathLength="1" class="a draw" style="--d:.8s;--t:2.4s" d="{b}" stroke="#E10600" stroke-width="14" fill="none" stroke-linecap="round"/>')
slide(8, 'paper', f'''
<div class="in">
 <h1 class="a rise" style="font-size:96px">Medicine <span class="hl" style="--d:.5s">needs</span> hierarchy.</h1>
 <svg class="abs" style="left:-20px;top:300px" width="1000" height="240" viewBox="0 0 1000 240">{braid()}</svg>
 <div class="abs a fade" style="--d:.9s;left:0;top:270px;font:800 26px Inter">CLINICAL RESPONSIBILITY</div>
 <div class="abs a fade" style="--d:1.1s;right:0;top:270px;font:800 26px Inter;color:#E10600">HUMAN DEFERENCE</div>
 <h2 class="a rise" style="--d:3.4s;position:absolute;top:590px;font-size:64px">But something else has become <span class="r">entangled</span> with it.</h2>
 <div class="t a rise" style="--d:4.6s;position:absolute;top:900px;font-size:40px">A person may carry greater clinical responsibility <span class="hl" style="--d:5.2s;font-weight:800">without possessing greater human worth.</span></div>
</div>''')

# 6  history 1: Mr / Dr
slide(9, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px">WHERE IT CAME FROM · 1</div>
 <div class="h a fade" style="font-size:190px;margin-top:10px;letter-spacing:-.05em;color:#0A47C2"><span data-to="1800" data-d=".2" data-t="2.2">1700</span></div>
 <div class="t a rise" style="--d:.8s;font-size:38px;font-weight:700;margin-top:-6px">The Royal College of Surgeons of London is founded.</div>
 <div style="display:flex;gap:28px;margin-top:40px">
  <div class="a pop cut" style="--d:2.4s;--r:-3deg;flex:1;text-align:center;padding:26px 10px"><div class="h" style="font-size:130px">Dr</div><div class="mono" style="font-size:19px;margin-top:6px">PHYSICIAN · UNIVERSITY</div></div>
  <div class="a pop cut" style="--d:3.2s;--r:3deg;flex:1;text-align:center;padding:26px 10px;background:#0B0B0B;color:#fff"><div class="h" style="font-size:130px">Mr</div><div class="mono" style="font-size:19px;margin-top:6px">SURGEON · GUILD CRAFT</div></div>
 </div>
 <div class="t a rise" style="--d:4.2s;margin-top:34px;font-size:34px">A badge of guild pride, not a rule of respect. Surgeons still keep “Mr” today.</div>
 <div class="a rise" style="--d:5.8s;margin-top:34px;border-top:6px solid #000;padding-top:22px"><div class="mono" style="font-size:22px;color:#0A47C2">1952 NOVEL · 1954 FILM</div><div class="h" style="font-size:50px;margin-top:8px">In <i>Doctor in the House</i>, Sir Lancelot Spratt’s ward round: <span class="hl" style="--d:6.6s">“Yes, sir.” “No, sir.”</span></div></div>
 <div class="src abs a fade" style="--d:7s;left:0;bottom:-6px;color:#0A47C2">Loudon, BMJ 2000. RCS England: Mr, Miss, Mrs, Ms or Mx (not Dr).</div>
</div>''')

# 7  history 2: India + Hofstede
def bar(label, v, col, d):
    return (f'<div style="display:flex;align-items:center;gap:16px;margin-top:14px"><div class="mono" style="width:80px;font-size:24px">{label}</div>'
            f'<div style="flex:1;height:54px;background:rgba(0,0,0,.08)"><div class="a grow" style="--d:{d}s;--t:1.2s;width:{v}%;height:100%;background:{col}"></div></div>'
            f'<div class="h" style="width:80px;font-size:46px"><span data-to="{v}" data-d="{d}" data-t="1.2">0</span></div></div>')
slide(10, 'paper', f'''
<div class="in">
 <div class="mono a fade" style="font-size:21px">WHERE IT CAME FROM · 2</div>
 <h1 class="a rise" style="font-size:72px;margin-top:14px">What did we <span class="b">retain,</span> reinforce, and never question?</h1>
 <svg class="abs" style="left:-10px;top:300px" width="1000" height="250" viewBox="0 0 1000 250">
  <path pathLength="1" class="a draw" style="--d:.9s;--t:2s" d="M110,70 C400,-30 700,0 870,150" fill="none" stroke="#0A47C2" stroke-width="7" stroke-dasharray="1" stroke-linecap="round"/>
  <g class="a pop" style="--d:.6s"><circle cx="110" cy="70" r="16" fill="#0B0B0B"/></g>
  <g class="a pop" style="--d:2.7s"><circle cx="870" cy="150" r="16" fill="#E10600"/></g>
 </svg>
 <div class="abs a fade" style="--d:.7s;left:0;top:395px;font:800 28px Inter">LONDON</div>
 <div class="abs a rise" style="--d:2.9s;right:20px;top:475px;font:800 26px Inter;text-align:right;line-height:1.25">Calcutta 1835<br>Madras 1835<br>Grant, Bombay 1845</div>
 <div class="t a rise" style="--d:3.6s;position:absolute;top:640px;font-size:34px">Indian societies already honoured teachers and elders. Colonial hospitals brought a ward ladder. <b>The question is what we kept.</b></div>
 <div class="abs a fade" style="--d:5s;left:0;right:0;top:840px"><div class="mono" style="font-size:20px;color:#0A47C2">HOFSTEDE · POWER DISTANCE INDEX</div>
  {bar('INDIA', 77, '#E10600', 5.2)}{bar('USA', 40, '#0A47C2', 5.5)}{bar('UK', 35, '#0A47C2', 5.8)}
  <div class="src" style="margin-top:16px;color:#0A47C2">IBM surveys, 1960s-70s. Relative scores: a direction, not a verdict.</div></div>
</div>''')

# 8  courtesy vs compulsion + Saar
slide(10, 'paper', '''
<div class="abs a wipe" style="--d:.2s;--t:.9s;left:0;top:0;width:540px;height:760px;background:#fff"></div>
<div class="abs a wipe" style="--d:.6s;--t:.9s;left:540px;top:0;width:540px;height:760px;background:#E10600"></div>
<div class="top" style="z-index:9"><span>BEFORE I LEAVE MEDICAL COLLEGE · 003</span><span style="color:#fff">@@N@@</span></div>
<div class="abs a rise" style="--d:1s;left:60px;top:190px;width:440px"><div class="mono" style="font-size:20px">A CHOICE</div><div class="h" style="font-size:66px;margin-top:10px">Choosing to address someone respectfully.</div></div>
<div class="abs a rise" style="--d:1.5s;left:600px;top:190px;width:430px;color:#fff"><div class="mono" style="font-size:20px">A COMPULSION</div><div class="h" style="font-size:60px;margin-top:10px">Feeling compelled to, because the consequences may be unpleasant.</div></div>
<div class="abs a fade" style="--d:2.4s;left:70px;top:800px;right:70px"><div class="t" style="font-size:34px">Students depend on faculty for <b>assessment, progression and recommendations.</b> The question is not whether we should say Sir or Madam, but <span class="hl" style="--d:3s">whether the choice is voluntary.</span></div></div>
<div class="abs" style="left:70px;top:1030px;right:70px;display:flex;align-items:baseline;gap:30px">
 <div class="h a fade" style="--d:5s;font-size:120px;position:relative">SIR<svg class="abs" style="left:-8px;top:40px" width="260" height="60"><path pathLength="1" class="a draw" style="--d:6s;--t:.5s" d="M0,30 L250,22" stroke="#E10600" stroke-width="10" fill="none"/></svg></div>
 <div class="h a slam" style="--d:6.6s;font-size:120px;color:#E10600">SAAR</div></div>
<div class="t abs a rise" style="--d:7.5s;left:70px;right:70px;bottom:104px;font-size:32px;font-weight:700">The vocabulary can change while the hierarchy survives.</div>
''')

# 9  logbook + roster
slide(9, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#E10600">WHAT HAPPENED TO ME · 1 & 2</div>
 <div class="cut a rise" style="--d:.3s;margin-top:20px;padding:22px 30px;font:700 40px/1.7 'JetBrains Mono',monospace;transform:rotate(-1deg)">
  <div>Dr. ______ <span class="a fade blink" style="--d:2.6s;color:#E10600;border-bottom:5px dashed #E10600;display:inline-block;min-width:150px;height:44px;vertical-align:middle"></span></div>
  <div>Dr. ______ <span style="display:inline-block;min-width:150px"></span></div></div>
 <h2 class="a rise" style="--d:1.4s;font-size:60px;margin-top:30px">I wrote “Dr.” before each name. I did not write “Sir” after it.</h2>
 <div class="t a rise" style="--d:2.6s;margin-top:16px;font-size:32px">A professor called me back from my hostel and asked what was wrong with it. <b>I was reprimanded for not showing enough respect <span class="r">on paper.</span></b></div>
 <div style="margin-top:34px;display:flex;flex-direction:column;gap:14px">
  <div class="a pop" style="--d:4.6s;--r:1deg;align-self:flex-end;background:#E10600;color:#fff;font:600 34px Inter;padding:16px 26px;border-radius:30px 30px 4px 30px">Which college did you study at?</div>
  <div class="a pop" style="--d:5.5s;--r:-1deg;align-self:flex-start;background:#0B0B0B;color:#fff;font:600 34px Inter;padding:16px 26px;border-radius:30px 30px 30px 4px">Are you an FMG?</div></div>
 <div class="t a rise" style="--d:6.4s;margin-top:24px;font-size:32px">I had asked about a duty schedule. The response became a question about <b>my background and standing.</b></div>
</div>''')

# 10 class
slide(9, 'ink', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#FF4A3D">WHAT HAPPENED TO ME · 3</div>
 <div class="t a rise" style="--d:.5s;margin-top:60px;font-size:44px">A final-year ward class. A professor repeatedly joked about my appearance. The comments continued despite my visible discomfort, in front of the group.</div>
 <h1 class="a rise" style="--d:3s;--t:1.2s;margin-top:60px;font-size:96px">I remember sitting there with <span style="color:#FF4A3D">tears rolling down my face.</span></h1>
 <div class="a rise cut" style="--d:5.8s;position:absolute;bottom:20px;left:0;right:0;background:#fff;color:#000;padding:24px 30px;font:500 31px/1.3 Fraunces,serif"><b>Not all of them.</b> I recount these not to suggest that every professor behaves this way, nor to diminish the many teachers who invest in their students. There is a difference between <b>correcting someone and diminishing them.</b></div>
</div>''')

# 11 signature
slide(9, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#E10600">THE SIGNATURE</div>
 <h1 class="a rise" style="--d:.2s;font-size:70px;margin-top:16px">A junior resident, when I questioned a house surgeon’s undocumented duties:</h1>
 <div class="a wipe" style="--d:1.3s;--t:2s;margin-top:34px;font:700 60px/1.4 'Noto Sans Malayalam',Inter;color:#E10600;border-left:10px solid #E10600;padding-left:26px">എടാ സർ അല്ലേ logbook sign ചെയ്ത് തരേണ്ട? വെറുതെ ഒരു പ്രശ്നമാക്കണോ?</div>
 <div class="t a fade" style="--d:3.6s;margin-top:20px;font-size:30px;opacity:.8">“Isn’t it the sir who signs your logbook? Why make it a problem?”</div>
 <div class="t a rise" style="--d:4.6s;margin-top:36px;font-size:44px;font-weight:800;line-height:1.1;letter-spacing:-.02em"><span class="hl" style="--d:4.9s">It was used as a tool to silence my dissent.</span></div>
 <div class="a stamp" style="--d:6.2s;--r:-4deg;position:absolute;bottom:62px;left:0"><span class="tag" style="font-size:40px">THE POSSIBILITY IS ENOUGH</span></div>
 <div class="t a fade" style="--d:7s;position:absolute;bottom:-12px;left:0;font-size:26px;opacity:.85">Nobody needs to say, “Do not question me, or I will refuse to sign.”</div>
</div>''')

# 12 fear vs respect + 87
slide(8.5, 'blue', '''
<div class="in">
 <h1 class="a rise" style="font-size:88px">Do not mistake our <span class="hl" style="--d:.9s">fear</span> for respect.</h1>
 <div class="t a fade" style="--d:1.3s;margin-top:18px;font-size:34px;color:#fff">Respect allows disagreement. Fear makes you calculate the cost of speaking.</div>
 <svg class="abs" style="left:0;top:430px" width="420" height="420" viewBox="0 0 420 420"><circle cx="210" cy="210" r="170" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="44"/>
  <circle pathLength="1" class="a ring" style="--d:2s;--t:2.2s;--off:.13" cx="210" cy="210" r="170" fill="none" stroke="#FFE14D" stroke-width="44" stroke-linecap="butt"/></svg>
 <div class="abs h" style="left:0;top:560px;width:420px;text-align:center;font-size:130px;color:#FFE14D"><span data-to="87" data-d="2" data-t="2.2" data-suf="%">0%</span></div>
 <div class="abs a rise" style="--d:2.6s;left:470px;top:490px;right:0"><div class="h" style="font-size:52px">of seniors expected juniors to say “Sir” or “Madam”.</div><div class="src" style="margin-top:18px;color:#fff">240 students, a South Indian medical college. Nallapu 2013.</div></div>
 <div class="t abs a rise" style="--d:5.2s;left:0;right:0;top:920px;font-size:30px;color:#fff">It does not show that honorifics cause ragging. The article’s worry: <b>a habit learnt as a student can be repeated as a senior.</b></div>
</div>''')

# 13 offices
slide(9.5, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#0A47C2">NOT ONLY MEDICINE</div>
 <h1 class="a rise" style="--d:.2s;font-size:84px;margin-top:14px">It is bigger than a hospital.</h1>
 <svg class="abs" style="left:0;top:260px" width="300" height="300" viewBox="0 0 300 300">
  <circle class="a fade" style="--d:1.6s" cx="150" cy="215" r="14" fill="none" stroke="#E10600" stroke-width="5"/>
  <g class="a drop" style="--d:.9s;--t:.7s"><path d="M150,60 C100,60 80,110 105,150 L150,215 L195,150 C220,110 200,60 150,60 Z" fill="#E10600" stroke="#000" stroke-width="6"/><circle cx="150" cy="112" r="20" fill="#fff"/></g></svg>
 <div class="abs a rise" style="--d:1.8s;left:330px;top:300px;right:0"><div class="mono" style="font-size:24px;color:#0A47C2">MATHUR · PALAKKAD · 31 AUG 2021</div><div class="h" style="font-size:54px;margin-top:10px">First panchayat in Kerala to drop <span class="hl" style="--d:2.6s">“Sir” and “Madam”</span>. Unanimous.</div></div>
 <div class="abs a rise" style="--d:3.6s;left:0;right:0;top:620px;display:flex;flex-direction:column;gap:14px">
  <div class="cut" style="padding:16px 22px;font:700 30px Inter"><span class="mono" style="color:#0A47C2">+3 PANCHAYATS</span> followed Mathur.</div>
  <div class="cut a rise" style="--d:4.3s;padding:16px 22px;font:700 30px Inter"><span class="mono" style="color:#0A47C2">2023</span> Order to drop Sir/Madam in schools.</div>
  <div class="cut a rise" style="--d:5s;padding:16px 22px;font:700 30px Inter;border-style:dashed"><span class="mono" style="color:#0A47C2">2025</span> Circular: say “Honourable” for ministers.</div></div>
 <div class="a stamp" style="--d:5.9s;--r:-7deg;position:absolute;right:0;top:545px"><span class="tag" style="color:#E10600;font-size:40px">CONTESTED</span></div>
 <div class="t abs a rise" style="--d:6.6s;left:0;right:0;top:930px;font-size:29px">In offices too, the habit is common, and a few have started asking why. Not a medical problem alone: <b>medicine keeps it while guarding evidence-based practice.</b></div>
 <div class="src abs a fade" style="--d:7.5s;left:0;bottom:-8px;color:#0A47C2">The News Minute; Onmanorama 2021, 2023, 2025.</div>
</div>''')

# 14 ER clip (overlay)
slide(12, 'clip', '''
<div class="abs" style="left:60px;top:100px;right:60px;text-shadow:0 4px 22px rgba(0,0,0,.7)">
 <div class="mono a fade" style="font-size:21px;--d:.1s">BREAKING THE ICE</div>
 <div class="h a rise" style="--d:.3s;font-size:96px;margin-top:10px">The junior says <span class="hl">“sir.”</span></div>
 <div class="h a rise" style="--d:1.6s;font-size:96px;margin-top:4px">The senior <span class="hl" style="--d:2.2s">gives his name.</span></div></div>
<div class="abs a rise" style="--d:4s;left:60px;right:60px;bottom:140px;text-shadow:0 4px 22px rgba(0,0,0,.75)"><div class="h" style="font-size:58px">That is how the ice breaks.</div></div>
<div class="lower a fade" style="--d:.8s;left:0;bottom:355px">ER · US · “YES, SIR.” … “PETER BENTON.” · ILLUSTRATION, NOT EVIDENCE</div>
''', 'V')

# 15 BBC clip (overlay)
slide(7, 'clip', '''
<div class="abs" style="left:60px;top:105px;right:60px;text-shadow:0 4px 22px rgba(0,0,0,.7)">
 <div class="h a slam" style="--d:.3s;font-size:128px">“Hi, I’m <span class="hl" style="--d:.9s">Adam.</span>”</div></div>
<div class="lower a fade" style="--d:.8s;left:0;bottom:355px">THIS IS GOING TO HURT · BBC · UK · ILLUSTRATION, NOT EVIDENCE</div>
<div class="abs a rise" style="--d:1.6s;left:60px;right:60px;bottom:140px;text-shadow:0 4px 22px rgba(0,0,0,.75)"><div class="h" style="font-size:58px">The one who holds the power goes first.</div><div class="mono" style="font-size:21px;margin-top:14px;opacity:.9">#HELLOMYNAMEIS · DR KATE GRANGER · NHS · 2013</div></div>
''', 'V')

# 16 NHS
def ringsvg(pct, d, col):
    return (f'<svg width="230" height="230" viewBox="0 0 260 260"><circle cx="130" cy="130" r="100" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="30"/>'
            f'<circle pathLength="1" class="a ring" style="--d:{d}s;--t:1.8s;--off:{1 - pct/100:.2f}" cx="130" cy="130" r="100" fill="none" stroke="{col}" stroke-width="30"/></svg>')
slide(10, 'ink', f'''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#7FA6FF">WHAT CHANGED IN THE NHS, AND WHAT DID NOT</div>
 <div style="margin-top:30px;border-left:8px solid #7FA6FF;padding-left:28px">
  <div class="a rise" style="--d:.4s"><div class="mono" style="font-size:32px;color:#7FA6FF">2001</div><div class="t" style="font-size:34px">Bristol inquiry: a “club culture”. The environment did not make speaking out safe.</div></div>
  <div class="a rise" style="--d:1.6s;margin-top:26px"><div class="mono" style="font-size:32px;color:#7FA6FF">2013</div><div class="t" style="font-size:34px">#hellomynameis: Dr Kate Granger, a doctor and patient, asks every clinician to say their name.</div></div>
  <div class="a rise" style="--d:2.8s;margin-top:26px"><div class="mono" style="font-size:32px;color:#7FA6FF">2020</div><div class="t" style="font-size:34px">One teaching hospital’s junior doctors, surveyed:</div></div></div>
 <div class="abs" style="left:0;top:720px;display:flex;gap:14px;align-items:center">
  <div style="position:relative">{ringsvg(43, 3.4, '#FFE14D')}<div class="abs h" style="inset:0;display:flex;align-items:center;justify-content:center;font-size:66px"><span data-to="43" data-d="3.4" data-t="1.8" data-suf="%">0%</span></div></div>
  <div class="t a fade" style="--d:3.6s;width:190px;font-size:24px">used first names for consultants</div>
  <div style="position:relative">{ringsvg(71, 4.2, '#FF4A3D')}<div class="abs h" style="inset:0;display:flex;align-items:center;justify-content:center;font-size:66px"><span data-to="71" data-d="4.2" data-t="1.8" data-suf="%">0%</span></div></div>
  <div class="t a fade" style="--d:4.4s;width:190px;font-size:24px">found those consultants more approachable</div></div>
 <div class="t abs a rise" style="--d:6.4s;left:0;right:0;bottom:50px;font-size:29px">One site. An association, not a cause. The NHS still shows <b>first names, formal titles and different conventions.</b></div>
 <div class="src abs a fade" style="--d:7.6s;left:0;bottom:-10px;color:#7FA6FF">Learning from Bristol (2001); Granger, BMJ 2015; Clin Med 2020, PMID 32675156.</div>
</div>''')

# 18 level field
names = ['Dr Surname', 'Professor Surname', 'Mr / Ms', 'First name']
nt = ''.join(f'<div class="a pop cut" style="--d:{1.2 + i*.35:.2f}s;--r:{(-3,2,-2,3)[i]}deg;display:inline-block;margin:0 16px 16px 0;padding:12px 24px;font:800 40px Inter">{n}</div>' for i, n in enumerate(names))
slide(9, 'paper', f'''
<div class="in">
 <div class="mono a fade" style="font-size:21px">A LEVEL PLAYING FIELD</div>
 <h1 class="a rise" style="--d:.1s;font-size:78px;margin-top:14px">What if everyone stated how they would like to be addressed?</h1>
 <div style="margin-top:36px">{nt}</div>
 <div class="t a rise" style="--d:3s;margin-top:20px;font-size:35px">Not to eliminate courtesy, but to <span class="hl" style="--d:3.4s;font-weight:800">remove the apprehension of getting it wrong.</span></div>
 <div class="t a rise" style="--d:4.8s;margin-top:20px;font-size:32px"><b>My argument:</b> when a junior can say a name, asking “why?” costs less, so questions, accountability and conversation come easier.</div>
 <div class="a stamp" style="--d:6.6s;--r:-3deg;position:absolute;bottom:78px;left:0"><span class="tag" style="font-size:34px;color:#000">ONE LEVER, NOT A CURE</span></div>
 <div class="src abs a fade" style="--d:7.4s;left:0;bottom:-10px">Not shown to prevent ragging or harassment; a form of address examines only one layer.</div>
</div>''')

# 19 note + close
slide(11, 'ink', '''
<div class="in">
 <h1 class="a rise" style="font-size:104px">This is my experience. <span class="r">Not everyone’s.</span></h1>
 <div class="t a fade" style="--d:1.4s;margin-top:28px;font-size:34px">I am not speaking for everyone. I am talking about <b>the hierarchy that exists</b>, as I lived it.</div>
 <h1 class="a rise" style="--d:3.6s;margin-top:60px;font-size:68px">Medicine requires authority. It does not require <span class="hl" style="--d:4.4s">unquestionability.</span></h1>
 <div class="t a rise" style="--d:6.2s;margin-top:34px;font-size:32px;font-family:Fraunces,serif">Perhaps the real measure of a healthy hierarchy is not how readily juniors stand when seniors enter, but how comfortably they can <b>sit, speak and question</b> in their presence.</div>
</div>''')

# 20 link
slide(4, 'yel', f'''
<div class="in">
 <h1 class="a rise" style="font-size:112px;margin-top:80px">Read the full article.</h1>
 <div class="t a rise" style="--d:.6s;margin-top:24px;font-size:40px;font-weight:700">“The embodied language of hierarchy”: reflections from 300+ days as a house surgeon. Every reference included.</div>
 <div class="a pop cut" style="--d:1.2s;--r:-1deg;margin-top:50px;padding:26px 34px"><div class="mono" style="font-size:22px;opacity:.7">LINK IN BIO</div><div class="mono" style="font-size:38px;margin-top:10px">{URL}</div></div>
</div>''')

total = len(S)
S = [((12 if i == total else d + (0 if t == 'clip' else 2)), t, b, k) for i, (d, t, b, k) in enumerate(S, 1)]
for i, (dur, theme, body, kind) in enumerate(S, 1):
    n = f'{i:02d} / {total}'
    body = body.replace('@@N@@', n)
    chrome = '' if '<div class="top"' in body else f'<div class="top"><span>BEFORE I LEAVE MEDICAL COLLEGE · 003</span><span>{n}</span></div>'
    sw = 'SWIPE →' if i < total else ''
    html = (f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../../../../../essays/fonts/fonts.css"><link rel="stylesheet" href="vox.css">'
            f'<style>@font-face{{font-family:"Noto Sans Malayalam";src:url(../../../../../essays/fonts/noto-sans-malayalam.ttf)}}</style></head>'
            f'<body class="{theme}"><div class="s">{chrome}{body}<div class="bot"><b>Dr. Sidharth Narayanan</b><span>House Surgeon, GMC Kozhikode</span><span class="sw">{sw}</span></div></div><script src="vox.js"></script></body></html>')
    open(f'{here}/s{i:02d}.html', 'w').write(html)
import json
json.dump([{'n': i + 1, 'dur': d, 'theme': t, 'kind': k} for i, (d, t, b, k) in enumerate(S)], open(f'{here}/meta.json', 'w'))
print(total, 'slides')
