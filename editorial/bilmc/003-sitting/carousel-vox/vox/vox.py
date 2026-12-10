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
 <div class="h a slam" style="--d:.2s;font-size:104px;line-height:.95">SIR. MADAM.<br><span style="color:#FF4A3D">DOCTOR SIR.</span></div>
 <div class="h a rise" style="--d:.9s;font-size:46px;margin-top:22px;line-height:1.08;letter-spacing:-.025em">How much of a <span class="hl" style="--d:1.4s;--t:.6s">colonial past</span> do we keep, even in a medical clinical system <span class="hl" style="--d:2.2s;--t:.6s">built on evidence?</span></div></div>
<svg class="abs" style="left:170px;top:530px" width="740" height="401" viewBox="60 20 960 520" fill="none" stroke="{CR}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
 <path pathLength="1" class="a draw" style="--d:.5s;--t:.6s" d="M120,500 L920,500 M150,478 L890,478 M180,455 L860,455"/>
 {cols}
 <path pathLength="1" class="a draw" style="--d:2.2s;--t:.7s" d="M180,215 L900,215 L900,185 L180,185 Z"/>
 <path pathLength="1" class="a draw" style="--d:2.7s;--t:.8s" d="M165,185 L540,62 L915,185 Z"/>
 <circle class="a pop" style="--d:3.2s" cx="540" cy="135" r="22"/>
 {figs1}
</svg>
<div class="abs a fade" style="--d:1.2s;left:60px;top:945px;font:700 17px 'JetBrains Mono';letter-spacing:.08em;color:{CR};opacity:.7">ILLUSTRATION · A COLONIAL-ERA MEDICAL COLLEGE, IMAGINED</div>
<div class="abs a rise" style="--d:5s;left:60px;right:60px;top:995px;color:#F4E8CE;font:600 29px/1.3 Inter">Reflections from 300+ days as a house surgeon at GMC Kozhikode: what we <b style="color:#FF4A3D">retained</b>, what we <b>reinforced</b>, and what we <b style="color:#7FA6FF">never questioned</b>.</div>
<div class="abs a fade" style="--d:6.4s;left:60px;right:60px;top:1175px;font:700 18px 'JetBrains Mono';letter-spacing:.06em;color:#F4E8CE"><span style="color:#FF4A3D">■ RED</span> A CRITIQUE &nbsp; <span>■ BLACK</span> AN INSIGHT &nbsp; <span style="color:#7FA6FF">■ BLUE</span> THE EVIDENCE</div>
""", 'M')

# 2  standing
figs = ''.join(f'<g class="a rise" style="--d:{.5 + i*.28:.2f}s">{person(120 + i*150, 330, 250, "#fff")}</g>' for i in range(6))
figs += '<g class="a rise" style="--d:2.3s">' + person(870, 340, 340, '#FF4A3D') + '</g>'
slide(7.5, 'ink', f'''
<div class="in">
 <div class="mono a fade" style="--d:.1s;font-size:21px;opacity:.75">WHERE IT BEGAN</div>
 <h1 class="a rise" style="--d:.2s;font-size:84px;margin-top:20px">I stood for over <span class="hl" style="--d:1.4s">two and a half hours</span> on a ward round.</h1>
 <div class="mono a fade" data-clock="9000" data-d="1.0" data-t="4.6" style="--d:.9s;font-size:176px;font-weight:800;letter-spacing:-.05em;margin-top:34px;color:#FF4A3D;line-height:1">0:00:00</div>
 <svg class="abs" style="left:-10px;top:560px" width="1000" height="380" viewBox="0 0 1000 380">{figs}</svg>
 <div class="t abs a rise" style="--d:3.6s;left:0;right:0;bottom:42px;font-size:30px">Residents, interns and students stood around participating, and <b>nobody seemed inclined to sit down.</b> My discomfort was not really about my legs. I had stumbled into something much larger: <b>the unspoken architecture of medical education.</b></div>
 <div class="src abs a fade" style="--d:4.8s;left:0;bottom:-8px">I do not wish to generalise this to every ward round or department.</div>
</div>''')

# 3  the turn: layers
layers = ['How we address seniors and staff', 'Who signs the logbook', 'Who approves the thesis', 'Who controls assessment', 'Who gets surgical exposure']
lay = ''.join(f'<div class="a drop cut" style="--d:{2.2 + i*.45:.2f}s;--t:.5s;margin-top:-6px;padding:14px 22px;font:800 30px Inter;transform:translateX({(i%2)*26-13}px);position:relative;z-index:{i}">{t}</div>' for i, t in enumerate(layers))
slide(8, 'paper', f'''
<div class="in">
 <h1 class="a rise" style="font-size:66px">More than just standing.</h1>
 <div class="t a rise" style="--d:.9s;margin-top:30px;font-size:46px;font-weight:800;line-height:1.1;letter-spacing:-.02em"><span class="hl" style="--d:1.2s">The discomfort was never only about standing.</span></div>
 <div class="t a fade" style="--d:1.7s;margin-top:20px;font-size:34px">It pointed to the many layers of hierarchy inside medical education:</div>
 <div style="margin-top:34px;width:760px">{lay}</div>
</div>''')

# 4  nobody
words = ['OBSERVATION', 'CORRECTION', 'REPRIMAND', 'REPETITION']
tg = ''.join(f'<div class="a stamp" style="--d:{1.3 + i*.55:.2f}s;--r:{(-4,3,-2,4)[i]}deg;margin:0 0 34px {i%2*70}px"><span class="tag">{w}</span></div>' for i, w in enumerate(words))
slide(7, 'red', f'''
<div class="in">
 <h1 class="a slam" style="font-size:112px;color:#fff">Nobody writes this rulebook.</h1>
 <div class="t a fade" style="--d:1s;margin:34px 0 28px;font-size:36px;color:#fff">Nobody gives us a written rule that a professor’s arrival requires everyone to stand. Instead, it is passed down through</div>
 {tg}
 <div class="t a rise" style="--d:3.9s;font-size:40px;font-weight:700;color:#fff">until the behaviour becomes automatic and we stop asking why.</div>
</div>''')

# 5  hierarchy entangled
def braid():
    xs = range(-200, 1300, 120)
    a = 'M-200,120 ' + ' '.join(f'C{x+40},60 {x+80},180 {x+120},120' for x in xs)
    b2 = 'M-200,120 ' + ' '.join(f'C{x+40},180 {x+80},60 {x+120},120' for x in xs)
    return (f'<g class="braidg"><path d="{a}" stroke="#0B0B0B" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<path d="{b2}" stroke="#E10600" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
slide(8, 'paper', f'''
<div class="in">
 <h1 class="a rise" style="font-size:96px">Medicine <span class="hl" style="--d:.5s">needs</span> hierarchy.</h1>
 <svg class="abs" style="left:-20px;top:300px" width="1000" height="240" viewBox="0 0 1000 240">{braid()}</svg>
 <div class="abs a fade" style="--d:.9s;left:0;top:270px;font:800 26px Inter">CLINICAL RESPONSIBILITY</div>
 <div class="abs a fade" style="--d:1.1s;right:0;top:270px;font:800 26px Inter;color:#E10600">HUMAN DEFERENCE</div>
 <h2 class="a rise" style="--d:3.4s;position:absolute;top:590px;font-size:56px">But something else has become <span class="r">entangled</span> with it: a hierarchy of human deference.</h2>
 <div class="t a rise" style="--d:4.6s;position:absolute;top:900px;font-size:40px">Carrying greater clinical responsibility <span class="hl" style="--d:5.2s;font-weight:800">does not mean possessing greater human worth.</span></div>
</div>''')

# 6  "Dr." not "Sir"
slide(9, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#E10600">WHAT HAPPENED TO ME · 1</div>
 <h1 class="a rise" style="--d:.2s;font-size:100px;margin-top:16px">I wrote “Dr.” <span class="hl" style="--d:1s">— not “Sir”.</span></h1>
 <div class="cut a rise" style="--d:.9s;margin-top:40px;padding:26px 34px;font:700 44px/1.7 'JetBrains Mono',monospace;transform:rotate(-1deg)">
  <div>Dr. ______ <span class="a fade blink" style="--d:2.6s;color:#E10600;border-bottom:5px dashed #E10600;display:inline-block;min-width:150px;height:48px;vertical-align:middle"></span></div>
  <div>Dr. ______ <span style="display:inline-block;min-width:150px"></span></div></div>
 <div class="t a rise" style="--d:2s;margin-top:56px;font-size:44px;font-weight:700">I wrote “Dr.” before each name and did not write “Sir” after it.</div>
 <div class="t a rise" style="--d:3.4s;margin-top:36px;font-size:40px">A professor called me back from my hostel in the afternoon, pointed at the entry, and asked what was wrong with it, <b>reprimanding me for not showing enough respect <span class="r">on paper.</span></b></div>
</div>''')

# 7  duty question -> pedigree check
slide(9, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#E10600">WHAT HAPPENED TO ME · 2</div>
 <h1 class="a rise" style="--d:.2s;font-size:76px;margin-top:16px">A duty question turned into a <span class="hl" style="--d:1s">pedigree check.</span></h1>
 <div class="t a rise" style="--d:1.6s;margin-top:30px;font-size:36px">When I asked about a duty schedule, I was asked:</div>
 <div style="margin-top:30px;display:flex;flex-direction:column;gap:18px">
  <div class="a pop" style="--d:2.6s;--r:1deg;align-self:flex-end;background:#E10600;color:#fff;font:600 44px Inter;padding:20px 32px;border-radius:34px 34px 4px 34px">Which college did you study at?</div>
  <div class="a pop" style="--d:3.6s;--r:-1deg;align-self:flex-start;background:#0B0B0B;color:#fff;font:600 44px Inter;padding:20px 32px;border-radius:34px 34px 34px 4px">Are you an FMG?</div></div>
 <div class="t a rise" style="--d:4.8s;margin-top:34px;font-size:35px">The insinuation: a locally trained student would never talk back.</div>
 <div class="t a rise" style="--d:6s;margin-top:22px;font-size:35px;font-weight:800">A practical question about duty became a test of <span class="r">background and standing.</span></div>
</div>''')

# 8  public mockery
slide(9, 'ink', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#FF4A3D">WHAT HAPPENED TO ME · 3 · PUBLIC MOCKERY ON THE WARD</div>
 <div class="t a rise" style="--d:.5s;margin-top:60px;font-size:42px">During a final-year ward class, a professor repeatedly joked about my appearance in front of the group, despite my visible discomfort.</div>
 <h1 class="a rise" style="--d:3s;--t:1.2s;margin-top:56px;font-size:96px">I remember sitting there with <span style="color:#FF4A3D">tears rolling down my face.</span></h1>
 <div class="a rise cut" style="--d:5.8s;position:absolute;bottom:20px;left:0;right:0;background:#fff;color:#000;padding:24px 30px;font:500 31px/1.3 Fraunces,serif"><b>Not every teacher is like this.</b> Many invest deeply in their students. But there is a clear line between <b>correcting someone and diminishing them.</b></div>
</div>''')

# 9  signature = leverage
slide(9, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#E10600">WHEN A SIGNATURE BECOMES LEVERAGE</div>
 <h1 class="a rise" style="--d:.2s;font-size:62px;margin-top:16px">When I questioned undocumented house-surgeon duties, a junior resident said:</h1>
 <div class="a wipe" style="--d:1.3s;--t:2s;margin-top:30px;font:700 58px/1.4 'Noto Sans Malayalam',Inter;color:#E10600;border-left:10px solid #E10600;padding-left:26px">എടാ സർ അല്ലേ logbook sign ചെയ്ത് തരേണ്ട? വെറുതെ ഒരു പ്രശ്നമാക്കണോ?</div>
 <div class="t a fade" style="--d:3.6s;margin-top:20px;font-size:30px;opacity:.8">“Isn’t it Sir who has to sign your logbook? Why make an issue out of nothing?”</div>
 <div class="t a rise" style="--d:4.6s;margin-top:34px;font-size:44px;font-weight:800;line-height:1.1;letter-spacing:-.02em"><span class="hl" style="--d:4.9s">Nobody even has to threaten to refuse a signature.</span></div>
 <div class="a stamp" style="--d:6.2s;--r:-4deg;position:absolute;bottom:150px;left:0"><span class="tag" style="font-size:40px">THE POSSIBILITY IS ENOUGH</span></div>
 <div class="t a fade" style="--d:7s;position:absolute;bottom:-12px;left:0;right:0;font-size:28px;opacity:.9">The possibility alone silences dissent when progression depends on approval.</div>
</div>''')

# 10 choice vs compulsion + Saar
slide(10, 'paper', '''
<div class="abs a wipe" style="--d:.2s;--t:.9s;left:0;top:0;width:540px;height:760px;background:#fff"></div>
<div class="abs a wipe" style="--d:.6s;--t:.9s;left:540px;top:0;width:540px;height:760px;background:#E10600"></div>
<div class="top" style="z-index:9"><span>BEFORE I LEAVE MEDICAL COLLEGE · 003</span><span style="color:#fff">@@N@@</span></div>
<div class="abs a rise" style="--d:1s;left:60px;top:190px;width:440px"><div class="mono" style="font-size:20px">A CHOICE</div><div class="h" style="font-size:62px;margin-top:10px">Choosing to be polite.</div></div>
<div class="abs a rise" style="--d:1.5s;left:600px;top:190px;width:430px;color:#fff"><div class="mono" style="font-size:20px">A COMPULSION</div><div class="h" style="font-size:54px;margin-top:10px">Feeling compelled to be deferential, for fear of unpleasant consequences.</div></div>
<div class="abs a fade" style="--d:2.4s;left:70px;top:800px;right:70px"><div class="t" style="font-size:34px">Courtesy matters, and there is nothing wrong with respectful address. But students depend on faculty for <b>assessment, progression and recommendations.</b> The question is <span class="hl" style="--d:3s">whether the choice is voluntary.</span></div></div>
<div class="abs" style="left:70px;top:1040px;right:70px;display:flex;align-items:baseline;gap:30px">
 <div class="h a fade" style="--d:5s;font-size:110px;position:relative">SIR<svg class="abs" style="left:-8px;top:40px" width="240" height="60"><path pathLength="1" class="a draw" style="--d:6s;--t:.5s" d="M0,30 L230,22" stroke="#E10600" stroke-width="10" fill="none"/></svg></div>
 <div class="h a slam" style="--d:6.6s;font-size:110px;color:#E10600">SAAR</div></div>
<div class="t abs a rise" style="--d:7.5s;left:70px;right:70px;bottom:104px;font-size:30px;font-weight:700">Even when the words or suffixes shift, hierarchy survives if speaking up carries a penalty.</div>
''')

# 11 fear vs respect
sf = ''.join(f'<g class="a rise" style="--d:{2.4 + i*.2:.2f}s">{person(110 + i*190, 300, 280, "#fff")}</g>' for i in range(5))
slide(9, 'blue', f'''
<div class="in">
 <h1 class="a slam" style="font-size:104px">Do not mistake <span class="hl" style="--d:.9s">fear</span> for respect.</h1>
 <div class="t a fade" style="--d:1.3s;margin-top:22px;font-size:36px;color:#fff">Silence, stiff posture, and “Sir” or “Madam” can all look like respect from the outside.</div>
 <svg class="abs" style="left:0;top:470px" width="1000" height="330" viewBox="0 0 1000 330">{sf}</svg>
 <div class="abs a rise" style="--d:3.8s;left:0;top:830px;width:455px;background:#fff;color:#000;padding:22px 26px"><div class="mono" style="font-size:20px;color:#0A47C2">TRUE RESPECT</div><div class="h" style="font-size:44px;margin-top:8px">allows disagreement.</div></div>
 <div class="abs a rise" style="--d:4.8s;right:0;top:830px;width:455px;background:#0B0B0B;color:#FFE14D;padding:22px 26px"><div class="mono" style="font-size:20px">FEAR</div><div class="h" style="font-size:44px;margin-top:8px">makes you calculate the cost of every word.</div></div>
</div>''')

# 12 what seniors expect
slide(9, 'blue', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#fff">WHAT SENIORS EXPECT</div>
 <h1 class="a rise" style="--d:.2s;font-size:80px;margin-top:14px">Seniors expect “Sir” and “Madam”.</h1>
 <svg class="abs" style="left:0;top:400px" width="420" height="420" viewBox="0 0 420 420"><circle cx="210" cy="210" r="170" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="44"/>
  <circle pathLength="1" class="a ring" style="--d:1.4s;--t:2.2s;--off:.13" cx="210" cy="210" r="170" fill="none" stroke="#FFE14D" stroke-width="44" stroke-linecap="butt"/></svg>
 <div class="abs h" style="left:0;top:530px;width:420px;text-align:center;font-size:130px;color:#FFE14D"><span data-to="87" data-d="1.4" data-t="2.2" data-suf="%">0%</span></div>
 <div class="abs a rise" style="--d:1.8s;left:470px;top:460px;right:0"><div class="h" style="font-size:48px">of surveyed students said seniors expected juniors to say “Sir” or “Madam”.</div><div class="src" style="margin-top:18px;color:#fff">240 students, a South Indian medical college. Nallapu 2013.</div></div>
 <div class="t abs a rise" style="--d:4s;left:0;right:0;top:880px;font-size:33px;color:#fff">This does not prove that honorifics cause ragging. But it shows a real risk: <b>a habit learnt as a student can easily be repeated when you become a senior.</b></div>
</div>''')

# 13 history (merged)
def bar(label, v, col, d):
    return (f'<div style="display:flex;align-items:center;gap:16px;margin-top:14px"><div class="mono" style="width:90px;font-size:26px">{label}</div>'
            f'<div style="flex:1;height:54px;background:rgba(0,0,0,.08)"><div class="a grow" style="--d:{d}s;--t:1.2s;width:{v}%;height:100%;background:{col}"></div></div>'
            f'<div class="h" style="width:80px;font-size:48px"><span data-to="{v}" data-d="{d}" data-t="1.2">0</span></div></div>')
slide(11, 'paper', f'''
<div class="in">
 <div class="mono a fade" style="font-size:22px">WHERE THE HABIT CAME FROM</div>
 <div style="display:flex;align-items:center;gap:22px;margin-top:6px">
  <div class="h a fade" style="font-size:130px;letter-spacing:-.05em;color:#0A47C2;width:330px"><span data-to="1800" data-d=".2" data-t="2.2">1700</span></div>
  <div class="a pop cut" style="--d:1.4s;--r:-3deg;flex:1;text-align:center;padding:14px 6px"><div class="h" style="font-size:76px">Dr</div><div class="mono" style="font-size:15px">PHYSICIAN</div></div>
  <div class="a pop cut" style="--d:2s;--r:3deg;flex:1;text-align:center;padding:14px 6px;background:#0B0B0B;color:#fff"><div class="h" style="font-size:76px">Mr</div><div class="mono" style="font-size:15px">SURGEON</div></div></div>
 <div class="t a rise" style="--d:2.6s;margin-top:22px;font-size:34px">The Royal College of Surgeons of London, 1800: “Mr” was a <b>badge of guild craft</b>, not a rule of subservience.</div>
 <svg style="margin:6px auto 0;display:block" width="880" height="220" viewBox="0 0 1000 250">
  <path pathLength="1" class="a draw" style="--d:3.2s;--t:1.8s" d="M110,70 C400,-30 700,0 870,150" fill="none" stroke="#0A47C2" stroke-width="7" stroke-dasharray="1" stroke-linecap="round"/>
  <circle cx="110" cy="70" r="16" fill="#0B0B0B"/><circle class="trav" r="11" fill="#E10600"/><circle cx="870" cy="150" r="16" fill="#E10600"/>
  <text x="40" y="125" font-family="Inter" font-weight="800" font-size="32">LONDON</text>
  <text x="990" y="210" text-anchor="end" font-family="Inter" font-weight="800" font-size="30">Calcutta, Madras 1835 · Bombay 1845</text></svg>
 <div class="t a rise" style="--d:4.4s;margin-top:6px;font-size:34px">British-founded colleges brought a ward ladder into societies that <b>already honoured teachers and elders.</b></div>
 <div class="a fade" style="--d:5.4s;margin-top:34px"><div class="mono" style="font-size:20px;color:#0A47C2">HOFSTEDE · POWER DISTANCE INDEX</div>
  {bar('INDIA', 77, '#E10600', 5.6)}{bar('USA', 40, '#0A47C2', 5.9)}{bar('UK', 35, '#0A47C2', 6.2)}
  <div class="src" style="margin-top:12px;color:#0A47C2">IBM surveys, 1960s-70s: a direction, not a verdict. Loudon, BMJ 2000; RCS England.</div></div>
</div>''')

# 14 Mathur
slide(9.5, 'paper', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#0A47C2">NOT JUST A HOSPITAL ISSUE</div>
 <h1 class="a rise" style="--d:.2s;font-size:84px;margin-top:14px">It is bigger than a hospital.</h1>
 <svg class="abs" style="left:0;top:260px" width="300" height="300" viewBox="0 0 300 300">
  <circle class="ripple" cx="150" cy="215" r="14" fill="none" stroke="#E10600" stroke-width="5"/>
  <g class="a drop" style="--d:.9s;--t:.7s"><path d="M150,60 C100,60 80,110 105,150 L150,215 L195,150 C220,110 200,60 150,60 Z" fill="#E10600" stroke="#000" stroke-width="6"/><circle cx="150" cy="112" r="20" fill="#fff"/></g></svg>
 <div class="abs a rise" style="--d:1.8s;left:330px;top:300px;right:0"><div class="mono" style="font-size:24px;color:#0A47C2">MATHUR · PALAKKAD · 31 AUG 2021</div><div class="h" style="font-size:54px;margin-top:10px">First panchayat in Kerala to drop <span class="hl" style="--d:2.6s">“Sir” and “Madam”</span>. Unanimous.</div></div>
 <div class="abs a rise" style="--d:3.6s;left:0;right:0;top:620px;display:flex;flex-direction:column;gap:14px">
  <div class="cut" style="padding:16px 22px;font:700 30px Inter"><span class="mono" style="color:#0A47C2">+3 PANCHAYATS</span> followed Mathur.</div>
  <div class="cut a rise" style="--d:4.3s;padding:16px 22px;font:700 30px Inter"><span class="mono" style="color:#0A47C2">2023</span> Order to drop Sir/Madam in schools.</div>
  <div class="cut a rise" style="--d:5s;padding:16px 22px;font:700 30px Inter;border-style:dashed"><span class="mono" style="color:#0A47C2">2025</span> Circular: say “Honourable” for ministers.</div></div>
 <div class="a stamp" style="--d:5.9s;--r:-7deg;position:absolute;right:0;top:545px"><span class="tag" style="color:#E10600;font-size:40px">CONTESTED</span></div>
 <div class="t abs a rise" style="--d:6.6s;left:0;right:0;top:930px;font-size:29px">The habit runs through public life and administration. These titles remain <b>deeply embedded, and contested,</b> in everyday institutions. Medicine is not alone, but it is the field that says it runs on evidence.</div>
 <div class="src abs a fade" style="--d:7.5s;left:0;bottom:-8px;color:#0A47C2">The News Minute; Onmanorama 2021, 2023, 2025.</div>
</div>''')

# 15 #hellomynameis (hero)
slide(11, 'red', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#fff">NHS · 2013</div>
 <h1 class="a slam" style="--d:.2s;font-size:112px;margin-top:10px;color:#fff;letter-spacing:-.04em">#hellomynameis</h1>
 <div class="abs a pop" style="--d:1s;--r:-4deg;left:90px;top:360px;width:600px;background:#fff;color:#000;box-shadow:12px 12px 0 #000">
  <div style="background:#0A47C2;color:#fff;text-align:center;padding:16px 10px 8px;font:800 74px/1 Inter;letter-spacing:-.03em">HELLO</div>
  <div style="background:#0A47C2;color:#fff;text-align:center;padding:0 10px 16px;font:600 30px Inter">my name is</div>
  <div style="padding:34px 20px 30px;text-align:center;font:italic 700 96px/1 Fraunces,serif">Kate</div></div>
 <div class="abs a rise" style="--d:2.4s;left:0;right:0;top:740px;color:#fff;font:600 35px/1.3 Inter">Dr Kate Granger, a doctor who was also a patient, noticed that many staff <b>never introduced themselves.</b> She asked every clinician to begin with their name.</div>
 <div class="abs a rise" style="--d:4.4s;left:0;right:0;top:950px"><span class="hl" style="--d:4.8s;font:800 50px/1.2 Inter;color:#000">The one who holds the power goes first.</span></div>
 <div class="src abs a fade" style="--d:5.4s;left:0;bottom:-10px;color:#fff">Granger, BMJ 2015; NHS. Illustration of a name badge.</div>
</div>''')

# 16 what if juniors heard it too
slide(10, 'ink', '''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#7FA6FF">FROM PATIENTS TO JUNIORS</div>
 <h1 class="a rise" style="--d:.2s;font-size:84px;margin-top:14px">What if juniors heard it too?</h1>
 <div class="a pop cut" style="--d:1.4s;--r:-1.5deg;margin-top:50px;background:#fff;color:#000;padding:26px 32px"><div class="mono" style="font-size:20px;color:#0A47C2">TO A PATIENT</div><div class="h" style="font-size:54px;margin-top:6px">“Hello, my name is…”</div></div>
 <div class="a pop cut" style="--d:2.6s;--r:1.5deg;margin:26px 0 0 60px;background:#E10600;color:#fff;padding:26px 32px"><div class="mono" style="font-size:20px">TO A JUNIOR</div><div class="h" style="font-size:54px;margin-top:6px">“Hi, I’m…”</div></div>
 <div class="t a rise" style="--d:4s;margin-top:44px;font-size:42px;font-weight:800;line-height:1.1;letter-spacing:-.02em">Same sentence. <span class="hl" style="--d:4.4s;color:#000">The senior goes first.</span></div>
 <div class="t a rise" style="--d:5.8s;margin-top:34px;font-size:34px"><b>My argument:</b> once a name is on the table, asking “why?” costs less, and questions come easier.</div>
</div>''')

# 17 NHS
def ringsvg(pct, d, col):
    return (f'<svg width="230" height="230" viewBox="0 0 260 260"><circle cx="130" cy="130" r="100" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="30"/>'
            f'<circle pathLength="1" class="a ring" style="--d:{d}s;--t:1.8s;--off:{1 - pct/100:.2f}" cx="130" cy="130" r="100" fill="none" stroke="{col}" stroke-width="30"/></svg>')
slide(10, 'ink', f'''
<div class="in">
 <div class="mono a fade" style="font-size:21px;color:#7FA6FF">WHAT CHANGED IN THE NHS, AND WHAT DID NOT</div>
 <div style="margin-top:30px;border-left:8px solid #7FA6FF;padding-left:28px">
  <div class="a rise" style="--d:.4s"><div class="mono" style="font-size:32px;color:#7FA6FF">2001</div><div class="t" style="font-size:34px">The Bristol inquiry describes a “club culture” in which speaking up did not feel safe.</div></div>
  <div class="a rise" style="--d:1.6s;margin-top:26px"><div class="mono" style="font-size:32px;color:#7FA6FF">2013</div><div class="t" style="font-size:34px">Dr Kate Granger, a doctor and patient, starts <span class="hl" style="--d:2s;font-weight:800;color:#000">#hellomynameis</span>: every clinician states their name.</div></div>
  <div class="a rise" style="--d:2.8s;margin-top:26px"><div class="mono" style="font-size:32px;color:#7FA6FF">2020</div><div class="t" style="font-size:34px">One teaching hospital surveys 410 junior doctors:</div></div></div>
 <div class="abs" style="left:0;top:690px;display:flex;gap:14px;align-items:center">
  <div style="position:relative">{ringsvg(43, 3.4, '#FFE14D')}<div class="abs h" style="inset:0;display:flex;align-items:center;justify-content:center;font-size:66px"><span data-to="43" data-d="3.4" data-t="1.8" data-suf="%">0%</span></div></div>
  <div class="t a fade" style="--d:3.6s;width:190px;font-size:24px">of consultants addressed by first name</div>
  <div style="position:relative">{ringsvg(71, 4.2, '#FF4A3D')}<div class="abs h" style="inset:0;display:flex;align-items:center;justify-content:center;font-size:66px"><span data-to="71" data-d="4.2" data-t="1.8" data-suf="%">0%</span></div></div>
  <div class="t a fade" style="--d:4.4s;width:190px;font-size:24px">of juniors found those consultants more approachable</div></div>
 <div class="t abs a rise" style="--d:6.4s;left:0;right:0;bottom:50px;font-size:29px">An association, not proof of cause. Formal titles still <b>coexist with first names</b> in the NHS.</div>
 <div class="src abs a fade" style="--d:7.6s;left:0;bottom:-10px;color:#7FA6FF">Learning from Bristol (2001); Granger, BMJ 2015; Clin Med 2020, PMID 32675156.</div>
</div>''')

# 18 levers + personal scope
names = ['Dr Surname', 'Professor Surname', 'Mr / Ms', 'First name']
nt = ''.join(f'<div class="a pop cut" style="--d:{1.2 + i*.35:.2f}s;--r:{(-3,2,-2,3)[i]}deg;display:inline-block;margin:0 16px 14px 0;padding:10px 22px;font:800 36px Inter">{n}</div>' for i, n in enumerate(names))
slide(11, 'paper', f'''
<div class="in">
 <div class="mono a fade" style="font-size:21px">A LEVEL PLAYING FIELD</div>
 <h1 class="a rise" style="--d:.1s;font-size:70px;margin-top:14px">What if everyone stated how they would like to be addressed?</h1>
 <div style="margin-top:46px">{nt}</div>
 <div class="t a rise" style="--d:3s;margin-top:6px;font-size:33px">It removes the guesswork. But naming is <span class="hl" style="--d:3.4s;font-weight:800">only one lever,</span> alongside transparent assessment, clear duties, and protection for those who question.</div>
 <div class="a rise" style="--d:5s;margin-top:34px;border-top:6px solid #000;padding-top:22px"><div class="h" style="font-size:54px">This is my experience. <span class="r">Not everyone’s.</span></div>
  <div class="t" style="margin-top:12px;font-size:31px">300+ days as a house surgeon: not every senior, not every hospital. The aim is <b>everyone equal in dignity, without erasing authority.</b></div></div>
</div>''')

# 19 link
slide(4, 'yel', f'''
<div class="in">
 <h1 class="a rise" style="font-size:104px;margin-top:50px">Read the full article.</h1>
 <div class="t a rise" style="--d:.6s;margin-top:22px;font-size:38px;font-weight:700">“The embodied language of hierarchy”: reflections from 300+ days as a house surgeon. Every reference included.</div>
 <div class="a pop cut" style="--d:1.2s;--r:-1deg;margin-top:40px;padding:24px 32px"><div class="mono" style="font-size:22px;opacity:.7">LINK IN BIO</div><div class="mono" style="font-size:36px;margin-top:10px">{URL}</div></div>
 <div class="h a rise" style="--d:2s;margin-top:44px;font-size:48px;line-height:1.08">What feels most familiar, or most in need of change, in your own clinical or workplace setting?</div>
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
            f'<body class="{theme} live"><div class="s">{chrome}{body}<div class="bot"><b>Dr. Sidharth Narayanan</b><span>House Surgeon, GMC Kozhikode</span><span class="sw">{sw}</span></div></div><script src="vox.js"></script></body></html>')
    open(f'{here}/s{i:02d}.html', 'w').write(html)
import json
json.dump([{'n': i + 1, 'dur': d, 'theme': t, 'kind': k} for i, (d, t, b, k) in enumerate(S)], open(f'{here}/meta.json', 'w'))
print(total, 'slides')
