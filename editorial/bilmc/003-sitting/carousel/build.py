# Article 003 carousel (Ledger look). Every number is from the article's verified sources; incidents are anonymised.
URL='medinn.in/bilmc/sitting-docs'
def run(tag,label): return f'<div class="run"><span>Before I Leave Medical College · 003</span><span class="tag {tag}">{label}</span></div>'
def foot(): return '<div class="foot"><div><b>Dr. Sidharth Narayanan</b> <span>· House Surgeon, GMC Kozhikode</span></div><div class="n">@@N@@</div></div>'
def src(t): return f'<p class="src">{t}</p>'
def big(n,label,color='var(--black)'): return f'<div style="display:flex;align-items:baseline;gap:22px;margin-top:34px"><span style="font-family:var(--serif);font-weight:600;font-size:200px;line-height:.8;color:{color}">{n}</span><span style="font-family:var(--serif);font-size:46px;line-height:1.1;max-width:520px">{label}</span></div>'
S=[]
S.append(f'''<section class="slide" id="s01">{run("insight","Article 003")}
<h1 class="h" style="font-size:150px;margin-top:6px">Sitting <span class="r">“Docs”!</span></h1>
<p class="sub" style="font-size:50px;margin-top:34px">Everyone remains standing.</p>
<p class="sub" style="font-size:36px;color:var(--grey)">Chairs, Sir and Madam, honorifics and ragging: the unwritten rules of rank in medical education.</p>
<div style="margin-top:auto;margin-bottom:100px"><p class="lab" style="margin-bottom:12px">How to read this series</p><div class="lab" style="display:flex;gap:30px;font-size:21px"><span><b style="color:var(--red)">■ Red</b> a critique</span><span><b>■ Black</b> an insight</span><span><b style="color:var(--blue)">■ Blue</b> the evidence</span></div></div>{foot()}</section>''')
S.append(f'''<section class="slide" id="s02">{run("critique","The ward round")}
<h2 class="h" style="margin-top:6px;font-size:84px">We stand before the patient and discuss them in <span class="r">English.</span></h2>
<p class="sub" style="font-size:44px">The patient, right in front of us, becomes the subject of a conversation they may not understand.</p>
<p class="sub" style="font-size:44px;font-weight:600;margin-top:34px">And all this time, we remain standing.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s03">{run("question","The question")}
<h2 class="h" style="margin-top:6px;font-size:92px">Why do we do this?</h2>
<div style="margin-top:44px;display:grid;gap:0;font-family:var(--serif);font-size:52px;line-height:1.15;font-weight:600">
<div style="padding:30px 0;border-top:3px solid var(--black)">Is standing a mark of respect?</div><div style="padding:30px 0;border-top:3px solid var(--black)">Is it a clinical necessity?</div><div style="padding:30px 0;border-top:3px solid var(--black);border-bottom:3px solid var(--black)">Or have we tied posture to seniority?</div></div>{foot()}</section>''')
S.append(f'''<section class="slide" id="s04">{run("evidence","The evidence")}
<h2 class="h" style="margin-top:6px;font-size:78px">A chair within three feet of the bed changed what doctors <span class="b">did.</span></h2>
{big("20×","higher odds that a physician sat, when the chair was placed by the bed","var(--blue)")}
<p class="sub" style="font-size:36px;margin-top:30px">38 of 60 encounters, against 5 of 65 in the control group. Patient satisfaction was higher, and time in the room did not increase.</p>
{src("Iyer et al., BMJ 2023: a randomised trial at a single hospital, so preliminary.")}{foot()}</section>''')
S.append(f'''<section class="slide" id="s05">{run("evidence","The evidence")}
<h2 class="h" style="margin-top:6px;font-size:78px">14 studies on sitting at the bedside.</h2>
<div style="display:flex;gap:18px;margin-top:40px"><div style="flex:10;background:var(--blue);color:#fff;padding:26px 22px"><div style="font-family:var(--serif);font-size:96px;font-weight:600;line-height:.9">10</div><div style="font-size:24px;margin-top:10px">at least one favourable outcome</div></div><div style="flex:3;border:3px solid var(--black);padding:26px 18px"><div style="font-family:var(--serif);font-size:96px;font-weight:600;line-height:.9">3</div><div style="font-size:24px;margin-top:10px">no difference</div></div><div style="flex:1.4;border:3px solid var(--red);padding:26px 14px"><div style="font-family:var(--serif);font-size:96px;font-weight:600;line-height:.9;color:var(--red)">1</div></div></div>
<p class="sub" style="font-size:36px;margin-top:30px">One study favoured standing. The authors noted a high risk of bias and low adherence to the assigned posture. Sitting is not magic. It is a reasonable, easy thing to encourage.</p>
{src("Houchens et al., J Gen Intern Med 2024, systematic review.")}{foot()}</section>''')
S.append(f'''<section class="slide" id="s06">{run("insight","The insight")}
<h2 class="h" style="margin-top:6px;font-size:84px">Perhaps the question is not <span class="r" style="text-decoration:line-through;text-decoration-thickness:7px">whether doctors should sit.</span></h2>
<p class="sub" style="font-size:52px;font-weight:600">Why are our wards not designed to make sitting easy?</p>
<p class="sub" style="font-size:36px;margin-top:30px">At Johns Hopkins, wall-mounted folding chairs in two of four units raised patient-reported sitting by residents more than education alone.</p>
{src("Golden et al., J Hosp Med 2024.")}{foot()}</section>''')
S.append(f'''<section class="slide t-red" id="s07">{run("critique","The hierarchy of standing")}
<h2 class="h" style="margin-top:6px;font-size:84px">A hierarchy of clinical responsibility became a hierarchy of <span class="r">deference.</span></h2>
<p class="sub" style="font-size:46px;margin-top:40px">The former is necessary.</p>
<p class="sub" style="font-size:46px;font-weight:600">The latter is not.</p>
<p class="sub" style="font-size:38px;margin-top:30px">A resident hesitates to sit because the professor is standing. An intern, because the resident is.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s08">{run("critique","Incident 1")}
<p class="lab" style="margin-top:6px;color:var(--grey)">In my anatomy posting</p>
<h2 class="h" style="font-size:84px;margin-top:12px">I was called back from my hostel for not saying “<span class="r">Dr. X Sir.</span>”</h2>
<p class="sub" style="font-size:56px">I was reprimanded for not showing enough respect.</p>
<p class="sub" style="font-size:46px;color:var(--grey)">The emphasis was on the prescribed form of address, not on the professional interaction.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s09">{run("critique","Incident 2")}
<p class="lab" style="margin-top:6px;color:var(--grey)">I asked about the duty schedule</p>
<h2 class="h" style="font-size:80px;margin-top:12px">I got no explanation. I was asked <span class="r">which college I came from.</span></h2>
<p class="sub" style="font-size:56px">And whether I was an FMG.</p>
<p class="sub" style="font-size:46px;color:var(--grey)">Questioning an established arrangement was read as a comment on my background and attitude.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s10">{run("critique","Incident 3")}
<p class="lab" style="margin-top:6px;color:var(--grey)">In my final year</p>
<h2 class="h" style="font-size:80px;margin-top:12px">Jokes about my appearance. In front of the group. <span class="r">Repeated.</span></h2>
<p class="sub" style="font-size:56px">I sat there with tears rolling down my face.</p>
<p class="sub" style="font-size:60px;font-weight:600;margin-top:30px">The session continued.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s11">{run("critique","The logbook")}
<h2 class="h" style="margin-top:6px;font-size:84px">“Isn’t it the sir who signs your logbook?”</h2>
<p class="sub" style="font-size:56px">That was the reply from a junior resident, when I questioned a house surgeon’s unlisted duties.</p>
<p class="sub" style="font-size:48px;font-weight:600;margin-top:30px">How freely can you question the person who certifies your completion?</p>
<p class="sub" style="font-size:46px;color:var(--grey)">How much silence in medical colleges is mistaken for respect?</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s12">{run("evidence","The evidence")}
<h2 class="h" style="margin-top:6px;font-size:78px">Students learn how to survive the institution.</h2>
{big("21/36","medical students reported humiliation in their teaching, in 29 incidents","var(--blue)")}
<p class="sub" style="font-size:36px;margin-top:30px">This is the hidden curriculum. Nobody has to tell an intern to stand. They watch, they absorb, and the next generation inherits it.</p>
{src("Lempp and Seale, BMJ 2004: a qualitative study at one UK medical school.")}{foot()}</section>''')
S.append(f'''<section class="slide t-black" id="s13">{run("insight","The takeaway")}
<p style="font-family:var(--serif);font-weight:600;font-size:84px;line-height:1.05;margin-top:10px">Respect should not be confused with <u style="text-decoration-thickness:6px;text-underline-offset:10px">silence.</u></p>
<p style="font-family:var(--serif);font-weight:600;font-size:84px;line-height:1.05;margin-top:30px">Seniority should not be confused with <u style="text-decoration-thickness:6px;text-underline-offset:10px">personal worth.</u></p>
<p class="cap" style="margin-top:36px;font-size:30px;color:#fff;opacity:.85">The real test of a healthy hierarchy is how comfortably juniors can sit, speak and question in its presence.</p>{foot()}</section>''')
S.append(f'''<section class="slide" id="s14">{run("question","Your turn")}
<h2 class="h" style="margin-top:6px;font-size:84px">Can an intern sit while a professor stands?</h2>
<div style="margin-top:34px;display:grid;gap:0;font-family:var(--serif);font-size:38px;line-height:1.2;font-weight:600">
<div style="padding:20px 0;border-top:3px solid var(--black)">Can a resident question a consultant without it being read as disrespect?</div>
<div style="padding:20px 0;border-top:3px solid var(--black)">Can a student address a professor by title without being reprimanded?</div>
<div style="padding:20px 0;border-top:3px solid var(--black);border-bottom:3px solid var(--black)">Can a patient question a doctor without feeling they are challenging authority?</div></div>{foot()}</section>''')
S.append(f'''<section class="slide t-black" id="s15">{run("insight","Read the full article")}
<p style="font-family:var(--serif);font-weight:600;font-size:96px;line-height:1.0;margin-top:10px">Want the full article and every source?</p>
<div style="margin:44px 0 0;background:#fff;color:var(--black);padding:34px 40px"><p class="lab" style="color:var(--grey)">Comment</p><p style="font-family:var(--mono);font-size:84px;font-weight:700;margin-top:6px;color:var(--red)">SIT</p><p style="font-family:var(--serif);font-size:34px;margin-top:10px">and I will send you the link.</p></div>
<p class="cap" style="margin-top:30px;font-size:28px;color:#fff;opacity:.8">Or read it at {URL}</p>{foot()}</section>''')
body='\n'.join(S);parts=body.split('@@N@@');total=len(parts)-1
body=''.join(p+(f'{i+1:02d} / {total:02d}' if i<total else '') for i,p in enumerate(parts))
open('slides.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BILMC 003 carousel</title><link rel="stylesheet" href="../../../system/ledger.css"></head><body>\n'+body+'\n</body></html>')
print(len(S),'slides')
