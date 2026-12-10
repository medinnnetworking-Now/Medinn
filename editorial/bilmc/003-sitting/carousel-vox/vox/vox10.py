# Final-draft 10-slide static carousel (author's draft, verified facts only). Writes x01..x10.html next to this file.
import os
here = os.path.dirname(os.path.abspath(__file__))
URL = 'medinn.in/bilmc/language-of-hierarchy'
S = []
def slide(theme, body): S.append((theme, body))

# 1
slide('ink', '''
<div class="in">
 <div class="mono" style="font-size:22px;color:#FF4A3D">BEFORE I LEAVE MEDICAL COLLEGE · 003</div>
 <h1 style="font-size:132px;margin-top:40px;line-height:.98;letter-spacing:-.04em">The British left in <span style="color:#FF4A3D">1947.</span></h1>
 <h1 style="font-size:100px;margin-top:28px;line-height:1.14;letter-spacing:-.035em"><span class="hl" style="color:#000;background:#FFE14D;padding:0 10px;animation:none">“Sir” and “Madam”</span> never did.</h1>
 <div class="t" style="margin-top:56px;font-size:36px;line-height:1.3">Ask yourself: why do we still address doctors, professors and administrators with words that reached us through colonial institutions?</div>
 <div class="t" style="margin-top:30px;font-size:33px;line-height:1.3;opacity:.9">Beneath the “politeness” sit fear, unwritten rules, and the undertones of hierarchy that still shape our colleges.</div>
 <div class="mono" style="position:absolute;bottom:30px;right:0;font-size:24px;color:#FF4A3D">SWIPE →</div>
</div>''')

# 2 torn clippings
def clip(src, text, rot, y, col='#fff'):
    return (f'<div class="abs" style="left:{40 + (rot % 2) * 0}px;right:40px;top:{y}px;transform:rotate({rot}deg);background:#F7F2E6;color:#1a1a1a;padding:16px 28px 30px;'
            f'box-shadow:6px 8px 0 rgba(0,0,0,.35);clip-path:polygon(0 0,100% 0,100% 94%,96% 100%,91% 95%,86% 100%,80% 94%,73% 100%,66% 95%,58% 100%,50% 94%,42% 100%,34% 95%,26% 100%,18% 94%,10% 100%,4% 95%,0 100%)">'
            f'<div class="mono" style="font-size:17px;color:#8a1c14;letter-spacing:.08em">{src}</div>'
            f'<div style="font:700 30px/1.2 Fraunces,serif;margin-top:6px">{text}</div></div>')
c = (clip('MEDICAL DIALOGUES · MUZAFFARPUR, BIHAR', '17 MBBS students suspended at SKMCH after allegations that juniors were forced to shave their heads and take humiliating postures.', -1.3, 285)
   + clip('NEWSBYTES · LUCKNOW', 'KGMU suspends 38 MBBS students for three months, after a video showed first-years bowing to greet seniors.', 1.1, 490)
   + clip('TELANGANA TODAY · FEB 2024', 'First-years said they called seniors “Sir” and “Madam”. The seniors still harassed them, they alleged.', -.9, 690)
   + clip('MEDICAL DIALOGUES · HYDERABAD', 'A third-year MBBS student at Gandhi Medical College suspended for a year after juniors alleged he made them address him as “sir”.', 1.2, 890))
slide('ink', f'''
<div class="in">
 <h1 style="font-size:72px;line-height:1.12">This isn’t a harmless quirk. <span class="hl" style="color:#000;background:#FFE14D;padding:0 10px;animation:none">Read the headlines.</span></h1>
 {c}
 <div class="src abs" style="left:0;right:0;bottom:-8px;font-size:18px">Allegations as reported by the outlets named; not findings of fact. All that glitters in Indian medical prestige may not be gold.</div>
</div>''')

# 3
slide('paper', '''
<div class="in">
 <div class="mono" style="font-size:21px;color:#E10600">BEFORE IT MAKES THE NEWS</div>
 <h1 style="font-size:92px;margin-top:14px;line-height:1">How submission becomes <span class="hl">muscle memory.</span></h1>
 <div class="t" style="margin-top:34px;font-size:36px;font-weight:700">Hierarchy is trained into your nervous system.</div>
 <div style="margin-top:34px;display:flex;flex-direction:column;gap:16px">
  <div class="cut" style="padding:16px 24px;font:700 32px/1.25 Inter">The reflexive jolt to stand the second a senior enters.</div>
  <div class="cut" style="padding:16px 24px;font:700 32px/1.25 Inter;margin-left:40px">Senior UGs and PGs expecting juniors, a year or two younger, to say “Sir” and “Madam”.</div>
  <div class="cut" style="padding:16px 24px;font:700 32px/1.25 Inter">Stacking titles into every sentence so you don’t seem rude.</div>
  <div class="cut" style="padding:16px 24px;font:700 32px/1.25 Inter;margin-left:40px">Never stepping out of line. Always on your toes.</div></div>
 <div class="t" style="margin-top:36px;font-size:36px;font-weight:800;line-height:1.15;letter-spacing:-.01em">Would anyone speak up against unfair duties, ragging or harassment when the power gap is enforced through everyday practice?</div>
</div>''')

# 4
slide('blue', '''
<div class="in">
 <div class="mono" style="font-size:21px;color:#fff">THE IRONY OF “PATIENT-CENTERED” MEDICINE</div>
 <div class="t" style="margin-top:20px;font-size:35px;color:#fff;line-height:1.3">We talk endlessly about moving from paternalism to patient-centered practice. Yet in our own wards, “Sir” and “Madam” follow every interaction, wrapped in performative politeness and hyper-humility.</div>
 <div class="h" style="margin-top:34px;font-size:50px;color:#FFE14D">The numbers point the same way:</div>
 <div style="margin-top:26px;display:flex;flex-direction:column;gap:20px">
  <div style="display:flex;gap:24px;align-items:center"><div class="h" style="font-size:96px;width:310px;color:#FFE14D">48.3%</div><div class="t" style="font-size:30px;color:#fff;line-height:1.25">ragging prevalence in the medical colleges sampled, higher than engineering (44.5%) and other courses (28.8%)<div class="src" style="color:#fff;margin-top:6px">UGC-commissioned psychosocial study, 2015</div></div></div>
  <div style="display:flex;gap:24px;align-items:center"><div class="h" style="font-size:96px;width:310px;color:#FFE14D">87%</div><div class="t" style="font-size:30px;color:#fff;line-height:1.25">of surveyed students at a South Indian medical college said seniors expected “Sir” or “Madam”<div class="src" style="color:#fff;margin-top:6px">240 students; Nallapu 2013</div></div></div>
  <div style="display:flex;gap:24px;align-items:center"><div class="h" style="font-size:96px;width:310px;color:#FFE14D">77</div><div class="t" style="font-size:30px;color:#fff;line-height:1.25">India’s Hofstede Power Distance score, against 40 for the USA and 35 for the UK<div class="src" style="color:#fff;margin-top:6px">IBM surveys, 1960s-70s: a direction, not a verdict</div></div></div></div>
</div>''')

# 5
rows = ['I wrote “Dr.” before each name and skipped “Sir” after it. A professor called me back from my hostel that afternoon to reprimand me for not showing enough respect on paper.',
        'I asked about a duty schedule. The reply: “Which college did you study at? Are you an FMG?”',
        'In final year, a professor kept joking about my appearance in front of the group until tears rolled down my face.',
        'When I questioned undocumented duties, a junior resident warned me: “Isn’t it Sir who signs your logbook? Why make it a problem?”']
rr = ''.join(f'<div style="display:flex;gap:20px;margin-top:22px"><div class="h" style="font-size:54px;color:#FF4A3D;width:46px">{i+1}</div><div class="t" style="font-size:31px;line-height:1.28">{t}</div></div>' for i, t in enumerate(rows))
slide('ink', f'''
<div class="in">
 <div class="mono" style="font-size:21px;color:#FF4A3D">FROM 300+ DAYS AS A HOUSE SURGEON</div>
 <h1 style="font-size:88px;margin-top:14px;line-height:1">What happens when you <span style="color:#FF4A3D">step out of line.</span></h1>
 {rr}
 <div class="src" style="margin-top:26px;font-size:19px">My experience, not everyone’s. Not every teacher is like this.</div>
</div>''')

# 6
slide('paper', '''
<div class="in">
 <div class="mono" style="font-size:21px;color:#0A47C2">THE IRONY</div>
 <h1 style="font-size:84px;margin-top:14px;line-height:1">The habit came with the institutions. <span class="hl">The question is still ours.</span></h1>
 <div class="t" style="margin-top:30px;font-size:34px;line-height:1.3">“Sir” and “Madam” reached our wards through colonial institutions, and many of us now follow their footsteps without asking why.</div>
 <div class="cut" style="margin-top:34px;padding:22px 28px"><div class="mono" style="font-size:20px;color:#0A47C2">UK · NHS</div><div class="t" style="font-size:30px;line-height:1.28;margin-top:6px">The Bristol Inquiry (2001) described a “club culture” in which speaking up did not feel safe. In 2013, Dr Kate Granger’s <b>#hellomynameis</b> asked every clinician to begin with their name. First names and “Dr Surname” are now common, though practice varies.</div></div>
 <div class="cut" style="margin-top:26px;padding:22px 28px;background:#0B0B0B;color:#fff"><div class="mono" style="font-size:20px;color:#FF4A3D">INDIA</div><div class="t" style="font-size:30px;line-height:1.28;margin-top:6px;color:#fff">We hold on to “Sir” and “Madam” as suffixes of seniority (“Doctor Sir”). In my reading, it often works as armour: politeness that protects you from retaliation.</div></div>
 <div class="src" style="margin-top:16px">Learning from Bristol (2001); Granger, BMJ 2015.</div>
</div>''')

# 7
slide('yel', '''
<div class="in">
 <div class="mono" style="font-size:21px">SOME PEOPLE ALREADY LIVE IT</div>
 <h1 style="font-size:104px;margin-top:20px;line-height:.98">“Call me by my name, <span style="color:#E10600">Sidharth.</span>”</h1>
 <div class="t" style="margin-top:44px;font-size:36px;line-height:1.3">I addressed a senior physician in his 60s–70s, a renowned researcher and public health activist, as “Sir”. His immediate response is the line above.</div>
 <div class="cut" style="margin-top:40px;padding:24px 30px;font:700 38px/1.25 Inter">In one sentence, it broke years of conditioning and supposed distance between us.</div>
 <div class="t" style="margin-top:36px;font-size:34px;line-height:1.3">Many medical professionals feel the same, whatever their age, experience or rank. That single moment showed me how much this matters in everyday interactions.</div>
</div>''')

# 8
slide('paper', '''
<div class="in">
 <div class="mono" style="font-size:21px;color:#E10600">A SMALL FIX</div>
 <h1 style="font-size:92px;margin-top:14px;line-height:1">State your name, the way we share <span class="hl">pronouns.</span></h1>
 <div class="t" style="margin-top:32px;font-size:35px;line-height:1.3">We share pronouns to avoid misgendering and remove discomfort. In the NHS, #hellomynameis encourages clinicians to state their names.</div>
 <div class="t" style="margin-top:26px;font-size:35px;line-height:1.3;font-weight:700">What if seniors in India did the same, saying whether they prefer:</div>
 <div style="margin-top:26px">
  <span class="cut" style="display:inline-block;margin:0 14px 14px 0;padding:10px 22px;font:800 38px Inter;transform:rotate(-2deg)">Dr Surname</span><span class="cut" style="display:inline-block;margin:0 14px 14px 0;padding:10px 22px;font:800 38px Inter;transform:rotate(2deg)">Professor Surname</span><span class="cut" style="display:inline-block;margin:0 14px 14px 0;padding:10px 22px;font:800 38px Inter;transform:rotate(-1deg)">First name</span></div>
 <div class="t" style="margin-top:20px;font-size:34px">It removes the fear of getting it wrong.</div>
 <div class="h" style="margin-top:34px;font-size:46px;line-height:1.08;color:#E10600">Respect allows disagreement. Fear makes you calculate the cost of speaking.</div>
</div>''')

# 9
slide('blue', '''
<div class="in">
 <div class="mono" style="font-size:21px;color:#fff">WHY MEDICINE SHOULD LEAD</div>
 <h1 style="font-size:96px;margin-top:14px;line-height:1;color:#fff">Why medicine should <span class="hl" style="color:#000;background:#FFE14D;padding:0 10px;animation:none">lead the shift.</span></h1>
 <div class="t" style="margin-top:36px;font-size:36px;line-height:1.3;color:#fff">Cultural hierarchies and “Sir/Madam” run through Indian society. This isn’t the medical fraternity’s burden alone.</div>
 <div class="t" style="margin-top:34px;font-size:36px;line-height:1.3;color:#fff">But as people who believe in evidence and modern science, we should not defend inherited colonial habits and deferential rituals unexamined.</div>
 <div class="h" style="margin-top:40px;font-size:54px;line-height:1.08;color:#FFE14D">If we interrogate every outdated clinical practice, we should question this one too.</div>
</div>''')

# 10
slide('ink', f'''
<div class="in">
 <h1 style="font-size:112px;line-height:.98;letter-spacing:-.04em">Burn the <span style="color:#FF4A3D">hierarchical ladder.</span></h1>
 <div class="t" style="margin-top:36px;font-size:38px;line-height:1.28">Drop the “Sirs” and “Madams”. Go by the prefixes we actually struggled to earn, Dr. and Professor, and even first names.</div>
 <div class="t" style="margin-top:26px;font-size:34px;line-height:1.28;opacity:.92">Titles shouldn’t build walls between colleagues. They should clarify roles and bring people closer.</div>
 <div class="h" style="margin-top:38px;font-size:50px;line-height:1.2"><span class="hl" style="color:#000;background:#FFE14D;padding:0 10px;animation:none">Seniors, residents, consultants: go first.</span> Tell your juniors your name. Drop the suffix.</div>
 <div class="cut" style="margin-top:40px;padding:22px 28px;background:#FFE14D;color:#000"><div class="mono" style="font-size:20px">SHARE THIS WITH YOUR BATCH · COMMENT “SIR” FOR THE FULL ESSAY & REFERENCES</div><div class="mono" style="font-size:34px;margin-top:10px">{URL}</div></div>
</div>''')

total = len(S)
for i, (theme, body) in enumerate(S, 1):
    n = f'{i:02d} / {total}'
    chrome = '' if i == 1 else f'<div class="top"><span>BEFORE I LEAVE MEDICAL COLLEGE · 003</span><span>{n}</span></div>'
    html = (f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../../../../../essays/fonts/fonts.css"><link rel="stylesheet" href="vox.css">'
            f'<style>@font-face{{font-family:"Noto Sans Malayalam";src:url(../../../../../essays/fonts/noto-sans-malayalam.ttf)}}</style></head>'
            f'<body class="{theme} live"><div class="s">{chrome}{body}<div class="bot"><b>Dr. Sidharth Narayanan</b><span>House Surgeon, GMC Kozhikode</span><span class="sw"></span></div></div><script src="vox.js"></script></body></html>')
    open(f'{here}/x{i:02d}.html', 'w').write(html)
print(total, 'slides')
