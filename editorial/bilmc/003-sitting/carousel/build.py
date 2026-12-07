# Article 003 carousel (Ledger look). Every number is from the article's verified sources; incidents are anonymised.
URL='medinn.in/bilmc/language-of-hierarchy'
def run(tag,label): return f'<div class="run"><span>Before I Leave Medical College · 003</span><span class="tag {tag}">{label}</span></div>'
def foot(): return '<div class="foot"><div><b>Dr. Sidharth Narayanan</b> <span>· House Surgeon, GMC Kozhikode</span></div><div class="n">@@N@@</div></div>'
def src(t): return f'<p class="src">{t}</p>'
def big(n,label,color='var(--black)'): return f'<div style="display:flex;align-items:baseline;gap:22px;margin-top:34px"><span style="font-family:var(--serif);font-weight:600;font-size:200px;line-height:.8;color:{color}">{n}</span><span style="font-family:var(--serif);font-size:46px;line-height:1.1;max-width:520px">{label}</span></div>'
S=[]
def H(t,size=84,mt=6): return f'<h2 class="h" style="margin-top:{mt}px;font-size:{size}px">{t}</h2>'
def P(t,size=46,w=400,mt=28,col=''): return f'<p class="sub" style="font-size:{size}px;font-weight:{w};margin-top:{mt}px;{("color:"+col) if col else ""}">{t}</p>'
def lab(t): return f'<p class="lab" style="margin-top:6px;color:var(--grey)">{t}</p>'
S.append(f'''<section class="slide" id="s01">{run("insight","Article 003")}
<h1 class="h" style="font-size:128px;margin-top:6px">The embodied language of <span class="r">hierarchy.</span></h1>
{P("Sir. Madam. Doctor Sir. What are we really saying?",54,500,34)}
{P("Standing, sitting and the culture of deference in medical education. Reflections from 300+ days as a house surgeon.",34,400,18,"var(--grey)")}
<div style="margin-top:auto;margin-bottom:100px"><p class="lab" style="margin-bottom:12px">How to read this series</p><div class="lab" style="display:flex;gap:30px;font-size:21px"><span><b style="color:var(--red)">■ Red</b> a critique</span><span><b>■ Black</b> an insight</span><span><b style="color:var(--blue)">■ Blue</b> the evidence</span></div></div>{foot()}</section>''')
S.append(f'''<section class="slide" id="s02">{run("question","Where it began")}
{H("I stood for over two and a half hours on a ward round.")}
{P("Nobody around me was inclined to sit. My discomfort was not really about my legs.",50,400,34)}
{P("I had stumbled upon something much larger: <b>the many layers of hierarchy</b> in medical education.",50,400,24)}{foot()}</section>''')
S.append(f'''<section class="slide" id="s03">{run("critique","The unwritten rules")}
{H("Nobody gives us a written instruction.",92)}
{P("Nobody announces that a professor’s arrival requires everyone to stand, or that a junior should hesitate before questioning a senior.",46,400,34)}
{P("It is taught through <b>observation, correction, reprimand and repetition</b>, until the behaviour becomes automatic and we stop asking why.",46,400,24)}{foot()}</section>''')
S.append(f'''<section class="slide" id="s04">{run("insight","The honorific")}
{H("Sir. Madam. Doctor Sir. Doctor Ma’am.",96)}
{P("There is nothing inherently wrong with them. Courtesy matters.",46,400,34)}
{P("But there is a difference between <b>choosing</b> to address someone respectfully and <b>feeling compelled</b> to, because the consequences of not doing so may be unpleasant.",46,400,24)}{foot()}</section>''')
S.append(f'''<section class="slide" id="s05">{run("critique","What happened to me · 1")}
{lab("In my anatomy posting, in first year")}
{H("I wrote “Dr.” before each name. I did not write “Sir” after it.",78,12)}
{P("It was a logbook reflection. A professor called me back from my hostel in the afternoon, pointed at the entry, and asked what was wrong with it. I was reprimanded for not showing enough respect <span class='r'>on paper.</span>",44,400,30)}{foot()}</section>''')
S.append(f'''<section class="slide" id="s06">{run("critique","What happened to me · 2")}
{lab("I asked about a duty schedule")}
{H("I got no answer. I was asked <span class='r'>which college I studied at.</span>",80,12)}
{P("And whether I was an FMG, insinuating that a student educated here would never talk back.",46,400,30)}
{P("A question about a schedule became a question about my background and standing.",40,400,22,"var(--grey)")}{foot()}</section>''')
S.append(f'''<section class="slide" id="s07">{run("critique","What happened to me · 3")}
{lab("Body shaming, by a professor, in my final year")}
{H("The jokes about my appearance continued. <span class='r'>In front of the group.</span>",78,12)}
{P("I remember sitting there with tears rolling down my face as the remarks went on.",46,400,30)}
{P("There is a difference between correcting someone and diminishing them.",46,600,24)}{foot()}</section>''')
S.append(f'''<section class="slide" id="s08">{run("critique","The signature")}
<p class="lab" style="margin-top:6px;color:var(--grey)">A junior resident, when I questioned a house surgeon’s undocumented duties</p>
<h2 class="h" style="margin-top:14px;font-size:70px;line-height:1.3;font-family:'Noto Sans Malayalam',var(--serif);font-weight:700">എടാ സർ അല്ലേ logbook sign ചെയ്ത് തരേണ്ട? വെറുതെ ഒരു പ്രശ്നമാക്കണോ?</h2>
{P("“Hey, isn’t it Sir who has to sign your logbook? Why make an issue out of nothing?”",44,400,34)}
{P("It was used as <b>a tool to silence my dissent.</b>",46,400,22)}{foot()}</section>''')
S.append(f'''<section class="slide" id="s09">{run("insight","Dependency")}
{H("Nobody needs to say, “I will refuse to sign.”",86)}
{P("The possibility is enough to change behaviour.",50,600,30)}
{P("Attendance, internal assessments, thesis approval, case exposure, recommendations: when you depend on someone for something important, <b>the freedom to disagree is not equal.</b>",40,400,26)}{foot()}</section>''')
S.append(f'''<section class="slide t-red" id="s10">{run("critique","Inherited hierarchy")}
{H("Medicine needs hierarchy. But something else has become <span class='r'>entangled</span> with it.",80)}
{P("A hierarchy of clinical responsibility has become entangled with a hierarchy of human deference.",44,400,34)}
{P("A person may carry greater clinical responsibility <b>without possessing greater human worth.</b>",44,400,24)}{foot()}</section>''')
S.append(f'''<section class="slide t-black" id="s11">{run("insight","The takeaway")}
<p style="font-family:var(--serif);font-weight:600;font-size:104px;line-height:1.02;margin-top:10px">Do not mistake our <u style="text-decoration-thickness:6px;text-underline-offset:10px">fear</u> for respect.</p>
<p style="font-family:var(--serif);font-size:46px;line-height:1.2;margin-top:44px;opacity:.92">They can look alike: both produce silence, formal language and standing when a senior enters.</p>
<p style="font-family:var(--serif);font-size:46px;line-height:1.2;margin-top:24px;opacity:.92">But respect allows disagreement. Fear makes you calculate the cost of speaking.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s12">{run("evidence","The evidence")}
{H("It travels downwards, among students.",78)}
<div style="display:flex;align-items:baseline;gap:22px;margin-top:34px"><span style="font-family:var(--serif);font-weight:600;font-size:200px;line-height:.8;color:var(--blue)">87%</span><span style="font-family:var(--serif);font-size:42px;line-height:1.1;max-width:470px">of seniors expected juniors to address them as Sir or Madam</span></div>
{P("In a survey of 240 students at a South Indian medical college. It does not show that honorifics cause ragging, but misused seniority remains a live problem.",38,400,30)}
<p class="src">Nallapu, SE Asian J Med Educ 2013.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s13">{run("evidence","The evidence")}
{H("In the UK, respect and first names coexist.",78)}
<div style="display:flex;gap:22px;margin-top:34px"><div style="flex:1;background:var(--blue);color:#fff;padding:26px 24px"><div style="font-family:var(--serif);font-size:110px;font-weight:600;line-height:.9">43%</div><div style="font-size:24px;margin-top:10px">of consultants addressed by first name</div></div><div style="flex:1;border:3px solid var(--blue);padding:26px 24px"><div style="font-family:var(--serif);font-size:110px;font-weight:600;line-height:.9;color:var(--blue)">71%</div><div style="font-size:24px;margin-top:10px">of juniors found those consultants more approachable</div></div></div>
{P("In my college, leaving off Sir in a logbook was treated as an offence. The survey cannot show cause, but the contrast is instructive.",38,400,30)}
<p class="src">Graham and Messer, Clin Med 2020: a single-centre survey of 410 junior doctors.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s14">{run("insight","What if we simply asked?")}
{H("What if everyone stated how they would like to be addressed?",78)}
{P("Dr Surname. Professor Surname. Mr or Ms. First name. Different forms in different settings.",42,400,30)}
{P("Not to eliminate courtesy. <b>To remove the apprehension of getting it wrong.</b>",44,400,22)}
{P("But it examines only one layer. Transparent logbooks and assessment, defined duties and protection for those who question are what loosen the dependency.",36,400,22,"var(--grey)")}{foot()}</section>''')
S.append(f'''<section class="slide" id="s15">{run("evidence","Back to the chair")}
{H("Behaviour follows design.",92)}
<div style="display:flex;align-items:baseline;gap:22px;margin-top:30px"><span style="font-family:var(--serif);font-weight:600;font-size:170px;line-height:.8;color:var(--blue)">38/60</span><span style="font-family:var(--serif);font-size:38px;line-height:1.1;max-width:420px">encounters where a physician sat, with a chair by the bed, against 5 of 65 without</span></div>
{P("If a chair can change how a clinician acts, what else have we normalised in the design of our hospitals without examining it?",38,400,28)}
<p class="src">Iyer et al., BMJ 2023: a single-hospital randomised trial.</p>{foot()}</section>''')
S.append(f'''<section class="slide t-black" id="s16">{run("insight","The measure")}
<p style="font-family:var(--serif);font-weight:600;font-size:80px;line-height:1.05;margin-top:10px">Medicine requires authority. It does not require <u style="text-decoration-thickness:6px;text-underline-offset:10px">unquestionability.</u></p>
<p style="font-family:var(--serif);font-size:46px;line-height:1.2;margin-top:44px;opacity:.92">The purpose is not to make everyone equal in experience or responsibility. It is to make everyone <b>equal in dignity.</b></p>{foot()}</section>''')
S.append(f'''<section class="slide t-black" id="s17">{run("insight","Read the full article")}
<p style="font-family:var(--serif);font-weight:600;font-size:92px;line-height:1.0;margin-top:10px">Want the full article, with every reference?</p>
<div style="margin:44px 0 0;background:#fff;color:var(--black);padding:34px 40px"><p class="lab" style="color:var(--grey)">Comment</p><p style="font-family:var(--mono);font-size:84px;font-weight:700;margin-top:6px;color:var(--red)">SIR</p><p style="font-family:var(--serif);font-size:34px;margin-top:10px">and I will send you the link.</p></div>
<p class="cap" style="margin-top:30px;font-size:28px;color:#fff;opacity:.8">Or read it at {URL}</p>{foot()}</section>''')
body='\n'.join(S);parts=body.split('@@N@@');total=len(parts)-1
body=''.join(p+(f'{i+1:02d} / {total:02d}' if i<total else '') for i,p in enumerate(parts))
open('slides.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BILMC 003 carousel</title><link rel="stylesheet" href="../../../system/ledger.css"><style>@font-face{font-family:"Noto Sans Malayalam";src:url(../../../../essays/fonts/noto-sans-malayalam.ttf);unicode-range:U+0D00-0D7F,U+200C-200D}</style></head><body>\n'+body+'\n</body></html>')
print(len(S),'slides')
