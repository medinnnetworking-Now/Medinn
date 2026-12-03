# Builds before-i-leave-medical-college/sitting-docs.html from the author's essay (source-original.docx), with citation fixes. Run from repo root.
import zipfile,re,html
e=html.escape
SL='sitting-docs'
x=zipfile.ZipFile('editorial/bilmc/003-sitting/source-original.docx').read('word/document.xml').decode()
items=[]
for p in re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S):
    t=''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>',p,flags=re.S)); t=html.unescape(t).strip()
    st=re.search(r'<w:pStyle w:val="([^"]+)"',p); st=st.group(1) if st else ''
    if t: items.append((st,t))
# ---- citation fixes: (old sentence, new sentence) ----
FIX={
"The study involved 120 postoperative inpatients. Patients perceived physicians who sat down as spending more time with them, despite no significant difference in the actual duration of the encounters.":
"The study involved 120 postoperative patients. Patients perceived the physician as spending more time with them when he sat down, although the actual duration of the encounters did not differ significantly.",
"A subsequent inpatient study by Swayden and colleagues also examined patient perceptions of communication and physician behaviour during hospital encounters.":
"A later cluster-randomised trial by Merel and colleagues, published in the Journal of Hospital Medicine in 2016, compared seated and standing posture during inpatient rounds. Patients of seated physicians were more likely to rate their physician highly on listening carefully and explaining things clearly, and posture did not change how long the physician spent in the room.",
"More recently, Houchens and colleagues published a systematic review in the Journal of General Internal Medicine in 2024, examining the effect of clinician posture on patient perceptions of communication in inpatient settings.":
"More recently, Houchens and colleagues published a systematic review in the Journal of General Internal Medicine in 2024, examining the effect of clinician posture on patient perceptions of communication in adult inpatient settings.",
"The authors concluded that eye-level communication appeared beneficial, while acknowledging heterogeneity in the available literature and limitations in the quality of evidence.":
"The authors concluded that, given how easy it is and its potential for benefit, clinicians should consider communicating at eye level with hospitalised patients, while acknowledging variation in interventions and outcomes, a generally high risk of bias, and low adherence to the assigned posture.",
"The study involved 51 hospitalist physicians and 125 patient encounters.":
"The study involved 51 hospitalist physicians and 125 patient encounters at a single hospital, so the findings are preliminary.",
"In May 2024, Golden and colleagues published Wall-mounted folding chairs to promote resident physician sitting at the hospital bedside in the Journal of Hospital Medicine.":
"In 2024, Golden and colleagues published Wall-mounted folding chairs to promote resident physician sitting at the hospital bedside in the Journal of Hospital Medicine.",
"The study examined the introduction of wall-mounted folding chairs in hospital units and compared them with education-only units.":
"The study, at Johns Hopkins Hospital, introduced wall-mounted folding chairs in two of four internal medicine units and compared them with education-only units.",
"The study surveyed 240 medical students at NRI Medical College in Andhra Pradesh.":
"The study surveyed 240 medical students at NRI Medical College in Andhra Pradesh and examined their perceptions of ragging.",
"The National Medical Commission’s 2024 National Task Force report on the mental health and well-being of medical students also documents continuing concerns around ragging and harassment.":
"The National Medical Commission’s 2024 task force on the mental health and well-being of medical students also documents continuing concerns around ragging and harassment.",
"The Indian Medical Service, formally constituted in 1897 through the amalgamation of the superior medical services of the presidencies, was organised around formal ranks and administrative responsibilities.":
"The Indian Medical Service, formally constituted in 1896 through the amalgamation of the medical services of the three presidencies, was a military medical service organised around formal ranks and administrative responsibilities, even though many of its members held civil appointments.",
"D. G. Crawford, writing about the service in 1907, explicitly described its organisation and rank as essentially military, even though many of its members were employed in civil appointments.":None,
}
DROP_PREFIX=("Eighty-seven per cent of seniors expected juniors",)
REF={ # sentence-start -> ref number(s)
"Swayden and colleagues, in a randomised":1,"A later cluster-randomised trial by Merel":2,"More recently, Houchens":3,"In December 2023, Iyer":4,"In 2024, Golden":5,
"Lefroy and colleagues, in their article":6,"Brown and Levinson’s politeness theory":7,"Lempp and Seale’s 2004":8,"A particularly relevant study is Nallapu":9,"The National Medical Commission’s 2024 task force":10,"The Indian Medical Service, formally constituted":11}
SOURCES=[
 "Swayden KJ, Anderson KK, Connelly LM, et al. Effect of sitting vs. standing on perception of provider time at bedside: a pilot study. <i>Patient Educ Couns</i> 2012;86(2):166-171.",
 "Merel SE, McKinney CM, Ufkes P, Kwan AC, White AA. Sitting at patients&rsquo; bedsides may improve patients&rsquo; perceptions of physician communication skills. <i>J Hosp Med</i> 2016;11(12):865-868. <a href=\"https://doi.org/10.1002/jhm.2634\" rel=\"noopener\" target=\"_blank\">doi:10.1002/jhm.2634</a>",
 "Houchens N, et al. Effect of clinician posture on patient perceptions of communication in the inpatient setting: a systematic review. <i>J Gen Intern Med</i> 2024. <a href=\"https://doi.org/10.1007/s11606-024-08906-4\" rel=\"noopener\" target=\"_blank\">doi:10.1007/s11606-024-08906-4</a>",
 "Iyer et al. Effect of chair placement on physicians&rsquo; behavior and patients&rsquo; satisfaction: randomized deception trial. <i>BMJ</i> 2023;383:e076309. <a href=\"https://www.bmj.com/content/383/bmj-2023-076309\" rel=\"noopener\" target=\"_blank\">bmj.com</a>",
 "Golden B, et al. Wall-mounted folding chairs to promote resident physician sitting at the hospital bedside. <i>J Hosp Med</i> 2024. <a href=\"https://doi.org/10.1002/jhm.13271\" rel=\"noopener\" target=\"_blank\">doi:10.1002/jhm.13271</a>",
 "Lefroy J, Bartlett M, Gay S, Hawarden A, Kinston R. What&rsquo;s in a name? A discussion of what medical students and junior doctors call their senior colleagues, and why it matters. <i>MedEdPublish</i> 2017.",
 "Brown P, Levinson SC. <i>Politeness: Some Universals in Language Usage</i>. Cambridge University Press; 1987.",
 "Lempp H, Seale C. The hidden curriculum in undergraduate medical education: qualitative study of medical students&rsquo; perceptions of teaching. <i>BMJ</i> 2004;329:770-773. <a href=\"https://pmc.ncbi.nlm.nih.gov/articles/PMC520997\" rel=\"noopener\" target=\"_blank\">PMC520997</a>",
 "Nallapu SSR. Students&rsquo; perceptions and feedback on ragging in a South Indian medical college. <i>SE Asian J Med Educ</i> 2013;7(2):33. <a href=\"https://doi.org/10.4038/seajme.v7i2.138\" rel=\"noopener\" target=\"_blank\">doi:10.4038/seajme.v7i2.138</a>",
 "National Medical Commission. Report of the National Task Force on the mental health and well-being of medical students, 2024. (Not to be confused with the Supreme Court-constituted National Task Force.)",
 "Indian Medical Service: formed 1896 by the amalgamation of the Bengal, Madras and Bombay medical services. See the history of public health in British India, <a href=\"https://pmc.ncbi.nlm.nih.gov/articles/PMC2763662\" rel=\"noopener\" target=\"_blank\">PMC2763662</a>.",
]
CRIT_START=("But does a hierarchy of clinical responsibility","Does the person with the highest","When does correction become humiliation","When does maintaining discipline","And when does the authority","How freely can a student question","And how much of the silence","There is a difference between respecting","Respect should not be confused","Seniority should not be confused","And professionalism should not be measured")
# ---- build body ----
body=[];sec=0;title=None;deck=None;first=True
for st,t in items:
    if st=='Title': title=t; continue
    if st=='Heading1' and deck is None: deck=t; continue
    if st=='Heading1' and t=='Before I Leave Medical College': continue
    if t.startswith(DROP_PREFIX) : 
        continue
    if t in FIX:
        if FIX[t] is None: continue
        t=FIX[t]
    if st=='Heading1': body.append(f'<h2>{e(t)}</h2>'); continue
    if st=='Heading2': body.append(f'<h3>{e(t)}</h3>'); continue
    para=e(t)
    for k,n in REF.items():
        if t.startswith(k) or (n==9 and 'Nallapu' in t and k.startswith('A particularly')): para+=f'<a class="ref" href="#ref-{n}">[{n}]</a>'; break
    cls=' class="crit"' if t.startswith(CRIT_START) else ''
    body.append(f'<p{cls}>{para}</p>')
# the Nallapu follow-on lines that depended on the dropped statistic
txt='\n'.join(body)
txt=txt.replace('<p>This is a particularly revealing finding.</p>','').replace('<p>The language of respect had become part of the social mechanism through which seniority was asserted among students themselves.</p>','<p>The language of respect can become part of the social mechanism through which seniority is asserted among students themselves.</p>')
# the list of single-line interaction examples
src=open('before-i-leave-medical-college/keep-the-lights-on.html').read().split('\n')
head='\n'.join(src[:14])
T='Sitting “Docs”! | Before I Leave Medical College'
D='Before I Leave Medical College. Dr. Sidharth Narayanan, a house surgeon at GMC Kozhikode, on chairs, Sir and Madam, ragging and the unwritten rules of rank in medical education.'
head=re.sub(r'<title>.*?</title>',f'<title>{e(T)}</title>',head)
head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{e(D)}">',head)
head=head.replace('keep-the-lights-on',SL)
head=re.sub(r'(og:title" content=")[^"]*',r'\g<1>'+e(T),head); head=re.sub(r'(og:description" content=")[^"]*',r'\g<1>'+e(D),head)
head=head.replace('bilmc-002-og.jpg','bilmc-003-og.jpg').replace('</head>','')
head=head.replace('Article 002','Article 003')
srcs=''.join(f'<li id="ref-{i+1}"><span>[{i+1}]</span> {s}</li>' for i,s in enumerate(SOURCES))
page=f'''{head}
<style>.prose h3{{font-family:var(--serif);font-size:1.15em;margin:1.6em 0 .4em}}.prose .ref{{font-family:var(--mono);font-size:.7em;color:var(--blue);text-decoration:none;vertical-align:super;margin-left:2px}}</style></head><body>
<div class="wrap">
 <div class="run"><a href="/before-i-leave-medical-college">&larr; Before I Leave Medical College</a><span class="tag insight">Article 003</span></div>
 <header class="head">
  <p class="k">Article 003</p>
  <h1>Sitting <span class="r">&ldquo;Docs&rdquo;!</span></h1>
  <p class="deck">{e(deck)}</p>
  <div class="by"><img src="/sidharth-2026.jpg" alt="Dr. Sidharth Narayanan" width="64" height="78"><p style="margin:0"><b>Dr. Sidharth Narayanan</b><span>House Surgeon, GMC Kozhikode<br>December 2026 &middot; 20 min read<span id="views" data-slug="{SL}" hidden></span></span></p></div>
  <p class="key"><span class="r"><b>Red</b> a critique</span><span><b>Black</b> an insight</span><span class="b"><b>Blue</b> the evidence</span></p>
 </header>
 <div class="sub-slot sub-bar" data-variant="bar"></div>
 <div class="prose">
{txt}
 </div>
 <section class="comments" id="comments" data-slug="{SL}" hidden>
  <h2>Say it anonymously</h2>
  <p>Have you sat, or stood, on a ward round? Did a title ever matter more than the question? Tell it honestly. No name, no login.</p>
  <div class="cm-list"></div>
  <form novalidate>
   <textarea name="text" maxlength="1000" placeholder="Your honest take&hellip;" aria-label="Your anonymous comment"></textarea>
   <div class="cm-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
   <div class="cm-row"><button type="submit">Send anonymously</button><span class="cm-count">0 / 1000</span></div>
   <div class="cm-msg" role="status" aria-live="polite"></div>
  </form>
  <p class="cm-note">Nothing about you is collected or stored with your comment. Please don&rsquo;t name individuals.</p>
 </section>
 <section class="sources"><h2>Sources and references</h2><ol>{srcs}</ol></section>
 <aside class="end">
  <p class="k">The series</p>
  <h2>Before I Leave Medical College</h2>
  <p>My take on medical education, written from inside it: where it stands, where the gaps are, and what a medical college could enable.</p>
  <div class="acts"><span class="sub-slot" data-variant="box"></span><a class="btn" href="/before-i-leave-medical-college">All articles</a><button class="btn" id="share" type="button">Share</button></div>
 </aside>
 <footer class="foot"><span><b>Dr. Sidharth Narayanan</b> &middot; House Surgeon, GMC Kozhikode</span><span>Published on <a href="/">Medinn</a></span></footer>
</div>
{src[-4] if False else ''}
<script>document.getElementById('share').addEventListener('click',function(){{var u=location.href,t=document.title;if(navigator.share){{navigator.share({{title:t,url:u}}).catch(function(){{}})}}else if(navigator.clipboard){{navigator.clipboard.writeText(u);this.textContent='Link copied'}}}});</script>
<script src="/essays/config.js"></script><script src="/essays/views.js"></script><script src="/essays/comments.js"></script><script src="/essays/subscribe.js"></script>
</body></html>
'''
open(f'before-i-leave-medical-college/{SL}.html','w').write(page)
print('built',len(txt.split()),'words, refs',page.count('class="ref"'))
