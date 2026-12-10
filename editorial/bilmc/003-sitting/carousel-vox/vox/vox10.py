# Author's final-draft 10-slide static carousel. Text is the author's, verbatim. Writes x01..x10.html next to this file.
import os
here = os.path.dirname(os.path.abspath(__file__))
URL = 'medinn.in/bilmc/language-of-hierarchy'
S = []
def slide(theme, body): S.append((theme, body))
HL = 'class="hl" style="color:#000;background:#FFE14D;padding:0 10px;animation:none"'

# 1
slide('ink', f'''
<div class="in">
 <div class="mono" style="font-size:25px;color:#FF4A3D;letter-spacing:.06em">DECEMBER 10 · HUMAN RIGHTS DAY</div>
 <h1 style="font-size:124px;margin-top:34px;line-height:.98;letter-spacing:-.04em">The British left in <span style="color:#FF4A3D">1947.</span></h1>
 <h1 style="font-size:96px;margin-top:24px;line-height:1.14;letter-spacing:-.035em"><span {HL}>“Sir” and “Madam”</span> never did.</h1>
 <div class="h" style="margin-top:50px;font-size:46px;line-height:1.1;color:#FFE14D">Clinical authority is earned. Equal human dignity is a right.</div>
 <div class="t" style="margin-top:34px;font-size:33px;line-height:1.3">Why do British knighthoods, fear, and unwritten rules of hierarchy still rule Indian colleges and hospitals?</div>
 <div class="mono" style="position:absolute;bottom:30px;right:0;font-size:24px;color:#FF4A3D">SWIPE →</div>
</div>''')

# 2 torn clippings
def clip(src, text, rot, y):
    return (f'<div class="abs" style="left:40px;right:40px;top:{y}px;transform:rotate({rot}deg);background:#F7F2E6;color:#1a1a1a;padding:16px 28px 30px;'
            f'box-shadow:6px 8px 0 rgba(0,0,0,.35);clip-path:polygon(0 0,100% 0,100% 94%,96% 100%,91% 95%,86% 100%,80% 94%,73% 100%,66% 95%,58% 100%,50% 94%,42% 100%,34% 95%,26% 100%,18% 94%,10% 100%,4% 95%,0 100%)">'
            f'<div class="mono" style="font-size:16px;color:#8a1c14;letter-spacing:.06em">{src}</div>'
            f'<div style="font:700 29px/1.2 Fraunces,serif;margin-top:6px">{text}</div></div>')
c = (clip('DEC 2026 · AIIMS DELHI · INDIA TODAY / ANI / MEDICAL DIALOGUES', 'Neurology HOD accused of slapping and humiliating a female resident during ICU rounds—with reports of pressure to withdraw the complaint.', -1.2, 275)
   + clip('DEC 2026 · SKMCH BIHAR · INDIA TODAY', '17 senior MBBS students suspended after juniors were allegedly forced to shave their heads.', 1.0, 465)
   + clip('NOV 2026 · KGMU &amp; GUJARAT · THE SUNDAY EXPRESS', '38 MBBS students suspended at KGMU; 19 disciplined in Vadodara and Rajkot over ragging.', -.9, 630)
   + clip('MAR 2026 · MAMC DELHI · THE ECONOMIC TIMES', 'Junior residents allege forced payments for seniors’ meals—“You can’t afford to be on the wrong side of them”.', 1.1, 790))
slide('ink', f'''
<div class="in">
 <h1 style="font-size:70px;line-height:1.14">This isn’t a harmless quirk. <span {HL}>Read the headlines.</span></h1>
 {c}
 <div class="h" style="position:absolute;left:0;right:0;bottom:-14px;font-size:38px;line-height:1.1;color:#FFE14D">All that glitters in Indian medical prestige may not be gold.</div>
</div>''')

# 3
slide('paper', '''
<div class="in">
 <h1 style="font-size:92px;line-height:1">How submission becomes <span class="hl">muscle memory.</span></h1>
 <div class="t" style="margin-top:30px;font-size:34px;font-weight:700">Before it ever makes the news, hierarchy is trained into your nervous system.</div>
 <div style="margin-top:28px;display:flex;flex-direction:column;gap:14px">
  <div class="cut" style="padding:14px 22px;font:700 30px/1.25 Inter">The reflexive jolt to stand the second a senior enters.</div>
  <div class="cut" style="padding:14px 22px;font:700 30px/1.25 Inter;margin-left:36px">Senior UGs and PGs expecting juniors—just a year or two younger—to call them “Sir” and “Madam”.</div>
  <div class="cut" style="padding:14px 22px;font:700 30px/1.25 Inter">Stacking titles into every sentence just so you don’t come off as rude.</div>
  <div class="cut" style="padding:14px 22px;font:700 30px/1.25 Inter;margin-left:36px">Never stepping out of line. Always on your toes.</div></div>
 <div class="t" style="margin-top:30px;font-size:35px;font-weight:800;line-height:1.15;letter-spacing:-.01em">Would anyone actually speak up against unfair duties, ragging, or harassment when the power gap is enforced through normalized everyday practices?</div>
</div>''')

# 4
slide('blue', '''
<div class="in">
 <h1 style="font-size:70px;line-height:1.02;color:#fff">The irony of “patient-centered” medicine.</h1>
 <div class="t" style="margin-top:20px;font-size:30px;color:#fff;line-height:1.3">We talk endlessly about shifting medicine from a paternalistic lens to patient-centered practice. Yet inside our own wards, “Sir” and “Madam” follow every interaction—infused with performative politeness and hyper-humility.</div>
 <div class="h" style="margin-top:28px;font-size:44px;color:#FFE14D">The data shows the pipeline clearly:</div>
 <div style="margin-top:20px;display:flex;flex-direction:column;gap:18px">
  <div style="display:flex;gap:22px;align-items:center"><div class="h" style="font-size:90px;width:290px;color:#FFE14D">48.3%</div><div class="t" style="font-size:29px;color:#fff;line-height:1.25">ragging prevalence in Indian medical colleges—the highest of any stream<div class="src" style="color:#fff;margin-top:6px">UGC Psychosocial Study</div></div></div>
  <div style="display:flex;gap:22px;align-items:center"><div class="h" style="font-size:90px;width:290px;color:#FFE14D">87%</div><div class="t" style="font-size:29px;color:#fff;line-height:1.25">of seniors at a South Indian medical college expected “Sir” or “Madam”<div class="src" style="color:#fff;margin-top:6px">Nallapu, 2013</div></div></div>
  <div style="display:flex;gap:22px;align-items:center"><div class="h" style="font-size:90px;width:290px;color:#FFE14D">77</div><div class="t" style="font-size:29px;color:#fff;line-height:1.25">Hofstede Power Distance Index: India 77 vs. USA 40 and UK 35</div></div></div>
</div>''')

# 5
rows = ['While writing a reflection on a first-year subject, I accidentally didn’t write the suffix “Ma’am” after a professor’s name. A professor called me back from my hostel that afternoon to reprimand me for not showing enough respect on paper.',
        'I asked about a duty schedule. The reply: “Which college did you study at? Are you an FMG?”',
        'In final year, a professor kept joking about my appearance in front of the group until tears rolled down my face.',
        'When I questioned undocumented duties, a junior resident warned me: “Isn’t it Sir who signs your logbook? Why make it a problem?”']
mal = ['എടാ സർ അല്ലേ logbook sign ചെയ്യണേ, അപ്പൊ ഒന്നും പറയാൻ നിക്കണ്ടാ',
       'എക്സാമിന് internal അല്ലേ വെറുതെ പ്രശ്നം ആക്കണോ?',
       'എടാ surgery okke ചെയ്യാൻ കിട്ടാൻ seniors സമ്മതിക്കണം, അപ്പൊ ഫസ്റ്റ് year ingane എല്ലാം പറയണ പോലെ ചെയ്യേണ്ടി വരും']
mq = ''.join(f'<div style="margin-top:8px;line-height:1.6"><span style="background:#FFE14D;color:#000;padding:4px 12px;font:700 28px/1.6 \'Noto Sans Malayalam\',Inter;-webkit-box-decoration-break:clone;box-decoration-break:clone">{m}</span></div>' for m in mal)
rr = ''.join(f'<div style="display:flex;gap:20px;margin-top:14px"><div class="h" style="font-size:46px;color:#FF4A3D;width:46px">{i+1}</div><div class="t" style="font-size:29px;line-height:1.24">{t}</div></div>' for i, t in enumerate(rows))
slide('ink', f'''
<div class="in">
 <h1 style="font-size:80px;line-height:1">What happens when you <span style="color:#FF4A3D">step out of line.</span></h1>
 <div class="mono" style="font-size:22px;margin-top:22px;color:#FF4A3D">FROM 300+ DAYS AS A HOUSE SURGEON:</div>
 {rr}
 <div class="mono" style="font-size:19px;margin-top:20px;color:#FF4A3D">IN THEIR WORDS:</div>
 {mq}
</div>''')

# 6
slide('paper', '''
<div class="in">
 <h1 style="font-size:84px;line-height:1">The irony is <span class="hl">almost absurd.</span></h1>
 <div class="t" style="margin-top:28px;font-size:33px;line-height:1.3">“Sir” and “Madam” hold zero context in India. They are literally British colonial titles. The people who brought them here moved on to more progressive norms decades ago—so why are we still following their outdated footsteps?</div>
 <div class="cut" style="margin-top:26px;padding:18px 24px"><div class="mono" style="font-size:19px;color:#0A47C2">UK NHS &amp; US</div><div class="t" style="font-size:31px;line-height:1.28;margin-top:6px">Colleagues use first names or “Dr. [Surname]”—a prefix that clarifies clinical role without demanding personal subservience. After the 2001 Bristol Inquiry exposed how a deferential “club culture” silences juniors, the NHS pushed <b>#hellomynameis</b> (2013) and flatter teams.</div></div>
 <div class="cut" style="margin-top:22px;padding:18px 24px;background:#0B0B0B;color:#fff"><div class="mono" style="font-size:19px;color:#FF4A3D">INDIA</div><div class="t" style="font-size:31px;line-height:1.28;margin-top:6px;color:#fff">We cling to “Sir” and “Madam” as suffixes of seniority (“Doctor Sir”, “John Doe Sir-ee”). Sociolinguists call this defensive politeness—linguistic armor against retaliation.</div></div>
</div>''')

# 7
slide('yel', '''
<div class="in">
 <h1 style="font-size:100px;line-height:.98">“Call me by my name, <span style="color:#E10600">Sidharth.</span>”</h1>
 <div class="t" style="margin-top:34px;font-size:34px;font-weight:700">Some people already recognize this—and live it.</div>
 <div class="t" style="margin-top:22px;font-size:33px;line-height:1.3">When I addressed a senior physician in his 60s–70s—a renowned researcher and public health activist—as “Sir,” his immediate response was:</div>
 <div class="cut" style="margin-top:28px;padding:22px 30px;font:700 40px/1.2 Inter;border-left:12px solid #E10600">“Call me by my name, Sidharth.”</div>
 <div class="t" style="margin-top:30px;font-size:32px;line-height:1.3">In one sentence, it broke years of conditioning and supposed distance between us. Many medical professionals feel the exact same way—regardless of age, experience, or clinical rank. That single moment showed me how much this matters in everyday interactions.</div>
</div>''')

# 8
slide('paper', '''
<div class="in">
 <h1 style="font-size:88px;line-height:1">State your name—the same way we share <span class="hl">pronouns.</span></h1>
 <div class="t" style="margin-top:28px;font-size:33px;line-height:1.3">We share pronouns to avoid misgendering and remove discomfort. In the UK and NHS, clinicians state their names to flatten the room.</div>
 <div class="t" style="margin-top:24px;font-size:33px;line-height:1.3;font-weight:700">What if seniors in India did the same—stating clearly whether they prefer Dr. Surname, Professor Surname, or their First Name?</div>
 <div style="margin-top:24px">
  <span class="cut" style="display:inline-block;margin:0 14px 14px 0;padding:10px 22px;font:800 36px Inter;transform:rotate(-2deg)">Dr. Surname</span><span class="cut" style="display:inline-block;margin:0 14px 14px 0;padding:10px 22px;font:800 36px Inter;transform:rotate(2deg)">Professor Surname</span><span class="cut" style="display:inline-block;margin:0 14px 14px 0;padding:10px 22px;font:800 36px Inter;transform:rotate(-1deg)">First Name</span></div>
 <div class="t" style="margin-top:14px;font-size:33px">It removes the fear of getting it wrong.</div>
 <div class="h" style="margin-top:30px;font-size:44px;line-height:1.08;color:#E10600">Respect allows disagreement. Fear makes you calculate the cost of speaking.</div>
</div>''')

# 9
slide('blue', f'''
<div class="in">
 <h1 style="font-size:96px;line-height:1;color:#fff">Why medicine must <span {HL}>lead the shift.</span></h1>
 <div class="t" style="margin-top:34px;font-size:33px;line-height:1.3;color:#fff">Innate cultural hierarchies and “Sir/Madam” have held out across all of Indian society—this isn’t the medical fraternity’s burden alone.</div>
 <div class="t" style="margin-top:28px;font-size:33px;line-height:1.3;color:#fff">But as proponents of evidence and believers in modern science, we cannot keep defending illogical colonial etymology and deferential rituals.</div>
 <div class="h" style="margin-top:36px;font-size:52px;line-height:1.08;color:#FFE14D">If we interrogate every outdated clinical practice, we should question and diffuse this out too.</div>
</div>''')

# 10
slide('ink', f'''
<div class="in">
 <h1 style="font-size:108px;line-height:.98;letter-spacing:-.04em">Burn the <span style="color:#FF4A3D">hierarchical ladder.</span></h1>
 <div class="t" style="margin-top:30px;font-size:35px;line-height:1.28">Drop the “Sirs” and “Madams.” Go by the prefixes we actually struggled to earn—Dr., Professor—and even first names.</div>
 <div class="t" style="margin-top:22px;font-size:32px;line-height:1.28;opacity:.92">Titles shouldn’t build walls between colleagues. They should clarify roles—and bring people closer.</div>
 <div class="h" style="margin-top:30px;font-size:46px;line-height:1.2"><span {HL}>If you’re a senior, resident, or consultant—go first.</span> Tell your juniors your name. Drop the suffix.</div>
 <div class="mono" style="margin-top:30px;font-size:20px;color:#FF4A3D;letter-spacing:.06em">HUMAN RIGHTS DAY · EQUAL HUMAN DIGNITY IS A RIGHT</div>
 <div class="cut" style="margin-top:12px;padding:20px 26px;background:#FFE14D;color:#000"><div class="mono" style="font-size:19px">SAY HI · DM ME</div><div class="h" style="font-size:50px;line-height:1.05;margin-top:8px">“Tell me where I am wrong.”</div><div class="mono" style="font-size:19px;margin-top:16px">FULL ESSAY &amp; REFERENCES · {URL}</div></div>
</div>''')

total = len(S)
for i, (theme, body) in enumerate(S, 1):
    n = f'{i:02d} / {total}'
    chrome = '' if i == 1 else f'<div class="top"><span>BEFORE I LEAVE MEDICAL COLLEGE · 003</span><span>{n}</span></div>'
    html = (f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../../../../../essays/fonts/fonts.css"><link rel="stylesheet" href="vox.css">'
            f'<style>@font-face{{font-family:"Noto Sans Malayalam";src:url(../../../../../essays/fonts/noto-sans-malayalam.ttf)}}</style></head>'
            f'<body class="{theme} live"><div class="s">{chrome}{body}<div class="bot"><b>Dr. Sidharth Narayanan</b><span>GMC Kozhikode · Human Rights Day, 10 Dec</span><span class="sw"></span></div></div><script src="vox.js"></script></body></html>')
    open(f'{here}/x{i:02d}.html', 'w').write(html)
print(total, 'slides')
