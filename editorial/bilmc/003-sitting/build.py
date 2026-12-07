# Builds before-i-leave-medical-college/language-of-hierarchy.html from the author's final draft (source-final-IJME.docx). Run from repo root.
import zipfile,re,html
e=html.escape
SL='language-of-hierarchy'
x=zipfile.ZipFile('editorial/bilmc/003-sitting/source-final-IJME.docx').read('word/document.xml').decode()
items=[]
for p in re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S):
    t=html.unescape(''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>',p,flags=re.S))).strip()
    st=re.search(r'<w:pStyle w:val="([^"]+)"',p); st=st.group(1) if st else ''
    if t: items.append((st,t))
# locate parts
i_abs=[i for i,(s,t) in enumerate(items) if t=='Abstract'][0]
abstract=items[i_abs+1][1]; kw=items[i_abs+2][1].replace('Keywords:','').strip()
i_decl=[i for i,(s,t) in enumerate(items) if s=='Heading2' and t=='Declarations'][0]
i_ref=[i for i,(s,t) in enumerate(items) if s=='Heading2' and t=='References'][0]
body_items=items[i_abs+3:i_decl]; refs=[t for s,t in items[i_ref+1:]]

ML="എടാ സർ അല്ലേ logbook sign ചെയ്ത് തരേണ്ട? വെറുതെ ഒരു പ്രശ്നമാക്കണോ?"
EN="Hey, isn’t it Sir who has to sign your logbook? Why make an issue out of nothing?"
def edit(t):
    if t.startswith("The clearest illustration of institutional dependency"):
        t=re.sub(r'A junior resident replied:.*?It was used as a tool to silence my dissent\.', 'A junior resident replied: \u201c'+ML+'\u201d In English: \u201c'+EN+'\u201d It was used as a tool to silence my dissent.', t, flags=re.S)
    t=t.replace("During my anatomy posting, I wrote a reflection in my CBME logbook","In my first year, during my anatomy posting, I wrote a reflection in my CBME logbook")
    return t
body_items=[(st,edit(t)) for st,t in body_items]
def link_refs(s):
    def r(m):
        nums=[n.strip() for n in m.group(1).split(',')]
        return ''.join(f'<a class="ref" href="#ref-{n}">[{n}]</a>' for n in nums)
    return re.sub(r'\s*\[(\d+(?:,\s*\d+)*)\]',lambda m:r(m),s)
CRIT=("Nobody gives us a written instruction","We often call this respect","Perhaps the real measure")
FIGS=[("I remember standing for over two and a half hours","s02-ward","critique","The ward round: my STAND bar runs down at 2:20 of 2:30."),
("Then I noticed something else","s03-reflex","critique","The corridor: nobody is told to stand. Everyone knows."),
("One of the most visible expressions","s04-honorific","insight","The question before the question: what do I call you?"),
("In my first year, during my anatomy posting","s05-logbook","critique","The logbook: &ldquo;Dr.&rdquo; before the name, no &ldquo;Sir&rdquo; after it."),
("During my obstetrics posting","s06-roster","critique","The roster: a question about a schedule becomes a question about my college."),
("In a final-year medicine ward class","s07-class","critique","The class: the room laughs. The dignity bar empties."),
("The clearest illustration of institutional dependency","s08-gate","critique","The signature gate: a junior resident&rsquo;s line, in Malayalam, as a tool to silence dissent."),
("But something else has become entangled","s10-entangled","critique","Clinical role and human deference, tangled together."),
("The most striking study concerns the chair","s15-chair","evidence","The chair: doctors sat in 38 of 60 encounters when it was within three feet of the bed, against 5 of 65 without it."),
("Nor does it stay with faculty.","s12-survey87","evidence","87% of seniors expected &ldquo;Sir&rdquo; or &ldquo;Madam&rdquo; in a survey of 240 students."),
("We often call this respect.","s11-fear","insight","Two identical rooms. In one, you fear the cost of speaking."),
("Lefroy and colleagues describe this uncertainty","s13-survey43","evidence","UK junior doctors: 43% used first names, 71% found those consultants more approachable."),
("Imagine a medical college","s14-asked","insight","What if everyone stated how they would like to be addressed?"),
]
FIGN=[0]
def figure(f,c,cap):
    FIGN[0]+=1
    return f'<figure class="fig {c}"><img class="px" src="/essays/img/px-{f}.png" width="960" height="396" loading="lazy" alt="Pixel scene. {cap}"><figcaption><b>Fig. {FIGN[0]}</b> &middot; {cap}</figcaption></figure>'
out=[]
for st,t in body_items:
    if st=='Heading2': out.append(f'<h2>{e(t)}</h2>'); continue
    para=link_refs(e(t))
    cls=' class="crit"' if t.startswith(CRIT) else ''
    out.append(f'<p{cls}>{para}</p>')
    for pre,f,c,cap in FIGS:
        if t.startswith(pre): out.append(figure(f,c,cap))
txt='\n'.join(out)
# reference list
def fmt_ref(i,r):
    r=e(r)
    r=re.sub(r'^\d+\.\s*','',r)
    r=re.sub(r'doi:(\S+)',lambda m:f'<a href="https://doi.org/{m.group(1)}" rel="noopener" target="_blank">doi:{m.group(1)}</a>',r)
    r=re.sub(r'Available from: (https?://\S+)',lambda m:f'Available from: <a href="{m.group(1)}" rel="noopener" target="_blank">{m.group(1)}</a>',r)
    return f'<li id="ref-{i}"><span>[{i}]</span> {r}</li>'
srcs=''.join(fmt_ref(i+1,r) for i,r in enumerate(refs))
# head from the 002 page template
src=open('before-i-leave-medical-college/keep-the-lights-on.html').read().split('\n')
head='\n'.join(src[:14])
T='The Embodied Language of Hierarchy | Before I Leave Medical College'
D='Before I Leave Medical College, Article 003. Dr. Sidharth Narayanan, a house surgeon at GMC Kozhikode, on Sir and Madam, honorifics, dependency and the culture of deference in medical education.'
head=re.sub(r'<title>.*?</title>',f'<title>{e(T)}</title>',head)
head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{e(D)}"><meta name="robots" content="noindex">',head)
head=head.replace('keep-the-lights-on',SL)
head=re.sub(r'(og:title" content=")[^"]*',r'\g<1>'+e(T),head); head=re.sub(r'(og:description" content=")[^"]*',r'\g<1>'+e(D),head)
head=head.replace('bilmc-002-og.jpg','bilmc-003-og.jpg').replace('Article 002','Article 003').replace('</head>','')
page=f'''{head}
<style>@font-face{{font-family:'Noto Sans Malayalam';src:url(/essays/fonts/noto-sans-malayalam.ttf);unicode-range:U+0D00-0D7F,U+200C-200D}}.prose p{{font-family:var(--serif),'Noto Sans Malayalam',serif}}.prose figure.fig img.px{{image-rendering:pixelated;border:0}}.prose .ref{{font-family:var(--mono);font-size:.7em;color:var(--blue);text-decoration:none;vertical-align:super;margin-left:2px}}.abs{{border:3px solid var(--black);padding:18px 22px;margin:30px 0 0;font-size:.95em;line-height:1.55}}.abs b{{font-family:var(--mono);font-size:.7em;letter-spacing:.1em;text-transform:uppercase;color:var(--red);display:block;margin-bottom:6px}}.abs .kw{{font-family:var(--mono);font-size:.75em;margin-top:10px;color:var(--grey)}}.decl{{font-family:var(--mono);font-size:13px;line-height:1.6;color:var(--grey);margin-top:34px;border-top:1px solid var(--line);padding-top:14px}}</style></head><body>
<div class="wrap">
 <div class="run"><a href="/before-i-leave-medical-college">&larr; Before I Leave Medical College</a><span class="tag insight">Article 003</span></div>
 <header class="head">
  <p class="k">Article 003 &middot; Commentary</p>
  <h1>The embodied language of <span class="r">hierarchy.</span></h1>
  <p class="deck">Standing, sitting and the culture of deference in medical education</p>
  <div class="by"><img src="/sidharth-2026.jpg" alt="Dr. Sidharth Narayanan" width="64" height="78"><p style="margin:0"><b>Dr. Sidharth Narayanan</b><span>House Surgeon, GMC Kozhikode &middot; reflections from 300+ days<br>December 2026 &middot; 22 min read<span id="views" data-slug="{SL}" hidden></span></span></p></div>
  <p class="key"><span class="r"><b>Red</b> a critique</span><span><b>Black</b> an insight</span><span class="b"><b>Blue</b> the evidence</span></p>
 </header>
 <div class="sub-slot sub-bar" data-variant="bar"></div>
 <div class="abs"><b>Abstract</b>{link_refs(e(abstract))}<div class="kw">Keywords: {e(kw)}</div></div>
 <div class="prose">
{txt}
 </div>
 <div class="decl">Conflict of interest: none declared. Funding: none. Author contribution: sole author. This is a reflective commentary on the author&rsquo;s own experience and published literature; it contains no patient data and no research participants.</div>
 <section class="comments" id="comments" data-slug="{SL}" hidden>
  <h2>Say it anonymously</h2>
  <p>How do you address your seniors, and how do they want to be addressed? Did a title ever matter more than the question? Tell it honestly. No name, no login.</p>
  <div class="cm-list"></div>
  <form novalidate>
   <textarea name="text" maxlength="1000" placeholder="Your honest take&hellip;" aria-label="Your anonymous comment"></textarea>
   <div class="cm-hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
   <div class="cm-row"><button type="submit">Send anonymously</button><span class="cm-count">0 / 1000</span></div>
   <div class="cm-msg" role="status" aria-live="polite"></div>
  </form>
  <p class="cm-note">Nothing about you is collected or stored with your comment. Please don&rsquo;t name individuals.</p>
 </section>
 <section class="sources"><h2>References</h2><ol>{srcs}</ol></section>
 <aside class="end">
  <p class="k">The series</p>
  <h2>Before I Leave Medical College</h2>
  <p>My take on medical education, written from inside it: where it stands, where the gaps are, and what a medical college could enable.</p>
  <div class="acts"><span class="sub-slot" data-variant="box"></span><a class="btn" href="/before-i-leave-medical-college">All articles</a><button class="btn" id="share" type="button">Share</button></div>
 </aside>
 <footer class="foot"><span><b>Dr. Sidharth Narayanan</b> &middot; House Surgeon, GMC Kozhikode</span><span>Published on <a href="/">Medinn</a></span></footer>
</div>
<script>document.getElementById('share').addEventListener('click',function(){{var u=location.href,t=document.title;if(navigator.share){{navigator.share({{title:t,url:u}}).catch(function(){{}})}}else if(navigator.clipboard){{navigator.clipboard.writeText(u);this.textContent='Link copied'}}}});</script>
<script src="/essays/config.js"></script><script src="/essays/views.js"></script><script src="/essays/comments.js"></script><script src="/essays/subscribe.js"></script>
</body></html>
'''
open(f'before-i-leave-medical-college/{SL}.html','w').write(page)
print('built',len(txt.split()),'body words;',len(refs),'refs; inline refs',page.count('class="ref"'))
