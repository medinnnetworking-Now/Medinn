# Article 003, Vox-style carousel: 20 slides (Instagram limit). Static (S), video window (V), motion graphic (M).
# Stills come from the author's clips (stills/), the mp4s in clips/ are what plays on V slides.
URL = 'medinn.in/bilmc/language-of-hierarchy'
def run(tag, label): return f'<div class="run"><span>Before I Leave Medical College · 003</span><span class="tag {tag}">{label}</span></div>'
def foot(): return '<div class="foot"><div><b>Dr. Sidharth Narayanan</b> <span>· House Surgeon, GMC Kozhikode</span></div><div class="n">@@N@@</div></div>'
def H(t, size=72): return f'<h2 class="h" style="margin-top:22px;font-size:{size}px;line-height:1.03">{t}</h2>'
def P(t, size=36, w=400, mt=18, col=''): return f'<p class="sub" style="font-size:{size}px;font-weight:{w};margin-top:{mt}px;{("color:" + col) if col else ""}">{t}</p>'
def badge(kind, txt): return f'<span class="kind {kind}">{txt}</span>'
def clip(img, title, meta, kind='V', secs='', cls='', tag=True):
    t = '<span class="ill">ILLUSTRATION · NOT EVIDENCE</span>' if tag else ''
    return f'<div class="clip {cls}"><img src="stills/{img}.png" alt="{title}"><span class="play">&#9654; {secs}</span>{t}<div class="lt"><b>{title}</b> <span>{meta}</span></div></div>'
S = []
ZOOM = {2:1.12,3:1.18,4:1.3,6:1.1,7:1.03,8:1.15,9:1.15,10:1.15,11:1.3,12:1.05,13:1.12,14:1,15:1.03,16:1.2,17:1.3,18:1.12,19:1.2}
def slide(tag, label, kind, body, cls='', ktxt=''):
    z = ZOOM.get(len(S) + 1, 1)
    if z != 1: body = f'<div style="zoom:{z}">{body}</div>'
    k = {'S': 'STATIC', 'V': '&#9654; VIDEO', 'M': 'MOTION'}[kind] + (' · ' + ktxt if ktxt else '')
    S.append(f'<section class="slide {cls}">{run(tag, label)}{badge(kind, k)}{body}{foot()}</section>')

# 1 cover (V)
slide('insight', 'Article 003', 'V',
 H('Sir. Madam. Doctor Sir. <span class="r">Doctor Ma’am.</span>', 96) + P('What are we really saying?', 46, 500, 20) +
 clip('doctor-in-the-house', 'Doctor in the House', 'UK · 1954', secs='6 s', cls='tall') +
 P('The embodied language of hierarchy. Reflections from 300+ days as a house surgeon.', 30, 400, 40, 'var(--grey)'),
 ktxt='1954 clip, the answer ends on “sir”')
# 2 standing (M)
slide('question', 'Where it began', 'M',
 H('I remember standing for over <span class="r">two and a half hours</span> on a ward round.', 70) +
 '<div class="clock"><span>0:00</span><i><u></u></i><span>2:30:00</span></div>' +
 P('Residents, interns and students stood around, participating, attempting to answer. Nobody seemed inclined to sit down.', 36, 400, 30) +
 P('My discomfort was not entirely about standing. <b>I had stumbled upon something much larger:</b> the many layers of hierarchy within medical education.', 36, 400, 24) +
 '<p class="cap">I do not wish to generalise this to every ward round or department.</p>', ktxt='stopwatch runs to 2:30')
# 3 unwritten (M)
slide('critique', 'The unwritten rules', 'M',
 H('Nobody gives us a <span class="r">written instruction.</span>', 80) +
 P('Nobody announces that a professor’s arrival requires everyone to stand. It is learnt through', 38, 400, 24) +
 '<div class="four"><b>observation</b><b>correction</b><b>reprimand</b><b>repetition</b></div>' +
 P('until the behaviour becomes automatic and we stop asking why.', 38, 400, 10), ktxt='four words land one by one')
# 5 hierarchy (S)
slide('insight', 'The hierarchy we need', 'S',
 H('Medicine needs hierarchy. <span class="r">But something else has become entangled with it.</span>', 62) +
 '<div class="tangle"><div class="a">Clinical responsibility<small>functional</small></div><div class="b">Human deference<small>inherited</small></div></div>' +
 P('A first-year student cannot make the decisions a senior resident makes.', 34, 400, 28) +
 P('A person may carry greater clinical responsibility <b>without possessing greater human worth.</b>', 38, 400, 20))
# 6 history: two guilds + the ward round (V)
slide('evidence', 'Where it came from · 1', 'V',
 H('Titles were <span class="b">badges</span> before they were rules.', 70) +
 clip('doctor-in-the-house-2', 'Doctor in the House', 'UK · 1954 · Sir Lancelot Spratt’s ward round', secs='5 s') +
 P('In Britain physicians were “Dr”, surgeons were craftsmen who became “Mr” (RCS London, 1800). Even now surgeons keep “Mr”. Satirised in the 1952 novel and 1954 film: <b>“Yes, sir.” “No, sir.”</b>', 33, 400, 52) +
 '<p class="src">Loudon, BMJ 2000. RCS England: Mr, Miss, Mrs, Ms or Mx (not Dr).</p>', ktxt='clip plays under the headline')
# 7 India timeline (M)
slide('evidence', 'Where it came from · 2', 'M',
 H('What did we <span class="b">retain</span>, reinforce, and never question?', 62) +
 '<div class="tl"><div><b>1835</b>Calcutta &amp; Madras medical colleges</div><div><b>1845</b>Grant Medical College</div><div><b>IMS</b>Indian Medical Service</div></div>' +
 P('Indian societies already honoured teachers and elders. Colonial hospitals brought a ward ladder. Simplistic to blame it all on colonial rule; the interesting question is what we kept.', 34, 400, 26) +
 '<div class="card">Hofstede power distance<br><b>India 77 · US 40 · UK 35</b><small>IBM surveys, 1960s–70s. A direction, not a verdict.</small></div>' +
 '<p class="src">Anshu &amp; Supe; Hofstede. Dates: add citation before posting.</p>', ktxt='timeline draws, then the index counts up')
# 8 politeness + Saar (S)
slide('critique', 'The honorific', 'S',
 H('Courtesy matters. <span class="r">Compulsion is the problem.</span>', 70) +
 P('Courtesy matters. But there is a difference between <b>choosing</b> to address someone respectfully and <b>feeling compelled</b> to because the consequences of not doing so may be unpleasant.', 36, 400, 24) +
 P('People who depend on a superior’s goodwill use more elaborate politeness. Students depend on faculty for <b>assessment, progression and recommendations.</b>', 34, 400, 22) +
 P('We may replace Sir with <b>Saar</b>, yet the power relationship may stay the same. <span class="r">The vocabulary can change while the hierarchy survives.</span>', 36, 500, 26) +
 '<p class="src">Brown &amp; Levinson (politeness theory), as applied in the article.</p>')
# 9 logbook
slide('critique', 'What happened to me · 1', 'S',
 H('I wrote “Dr.” before each name. I did not write “Sir” after it.', 62) +
 '<div class="log"><div><s>Dr. ______</s><em>Sir</em></div><div><s>Dr. ______</s><em>Sir</em></div></div>' +
 P('A professor called me back from my hostel in the afternoon, pointed at the entry, and asked what was wrong with it.', 36, 400, 24) +
 P('I was reprimanded for not showing sufficient respect <span class="r">on paper.</span>', 40, 600, 22))
# 10 roster
slide('critique', 'What happened to me · 2', 'S',
 H('I asked about a duty schedule. I was asked <span class="r">which college I had studied at.</span>', 60) +
 '<div class="bubbles"><span>Which college did you study at?</span><span>Are you an FMG?</span></div>' +
 P('I had asked about a duty schedule. The response became a question about my background and standing.', 36, 400, 30) +
 P('The issue had shifted from the substance to the performance of respect.', 36, 600, 20))
# 11 class + limit
slide('critique', 'What happened to me · 3', 'S',
 H('I remember sitting there with <span class="r">tears rolling down my face.</span>', 66) +
 P('A final-year ward class. A professor repeatedly joked about my appearance. The comments continued despite my visible discomfort, in front of the group.', 36, 400, 28) +
 '<div class="note"><b>Not all of them.</b> I recount these not to suggest that every professor behaves this way, nor to diminish the many teachers who invest in their students. There is a difference between <b>correcting someone and diminishing them.</b></div>')
# 12 signature + leverage
slide('critique', 'The signature', 'S',
 H('“Isn’t it the sir who signs your logbook?”', 62) +
 '<p class="ml">എടാ സർ അല്ലേ logbook sign ചെയ്ത് തരേണ്ട? വെറുതെ ഒരു പ്രശ്നമാക്കണോ?</p>' +
 P('A junior resident, when I questioned a house surgeon’s undocumented duties. <b>It was used as a tool to silence my dissent.</b>', 36, 400, 22) +
 P('Nobody needs to say, “Do not question me, or I will refuse to sign.” <span class="r">The possibility is enough.</span>', 38, 500, 26) +
 '<p class="cap">English rendering of the Malayalam line: author to confirm.</p>')
# 13 fear + 87
slide('critique', 'Fear is not respect', 'M',
 H('Do not mistake our <u>fear</u> for respect.', 72) +
 '<div class="split"><div><span class="lab">Respect</span>allows disagreement</div><div class="x"><span class="lab">Fear</span>makes you calculate the cost of speaking</div></div>' +
 P('Silence is not evidence of respect, and obedience is not evidence of professional maturity.', 34, 400, 28) +
 '<div class="card red"><b>87%</b> of seniors expected juniors to say “Sir” or “Madam” (240 students, a South Indian medical college). <small>It does not show that honorifics cause ragging. The article’s worry: a habit learnt as a student can be repeated as a senior.</small></div><p class="src">Nallapu, SE Asian J Med Educ 2013.</p>', ktxt='split card opens, 87 counts up')
# 14 offices
slide('evidence', 'Not only medicine', 'M',
 H('It is bigger than a hospital.', 76) +
 '<div class="pin"><b>Mathur, Palakkad · 31 Aug 2021</b>First panchayat in Kerala to drop “Sir” and “Madam” in its office. Unanimous. Three more followed.</div>' +
 '<div class="pull"><div><b>2023</b>Child-rights order: drop Sir/Madam in schools</div><div class="c"><b>2025</b>Circular: say “Honourable” for ministers</div><span class="stamp">CONTESTED</span></div>' +
 '' +
 P('In offices too, the habit is common, and a few have started asking why. This is not a medical problem alone. Medicine keeps it while guarding evidence-based practice.', 34, 400, 30) +
 '<p class="src">The News Minute; Onmanorama 2021, 2023, 2025.</p>', ktxt='map pin, headlines slide in')
# 15 other rooms (V)
slide('evidence', 'Breaking the ice', 'V',
 H('The junior says “sir.” The senior <span class="b">gives his name.</span>', 62) +
 '<div class="trio duo">' + clip('er-carter-benton', 'ER', 'US · “Yes, sir.” … “Peter Benton.”', secs='12 s', tag=False) +
 clip('this-is-going-to-hurt', 'This Is Going to Hurt', 'BBC · UK · “Hi, I’m Adam.”', secs='5 s', tag=False) + '</div>' +
 P('In 1954 the student ends every answer with “sir” and nothing comes back. Here the junior may still say it, but <b>the senior goes first: a name, a handshake, “I’m Adam”.</b> That is how the ice breaks.', 33, 400, 34) +
 '<p class="cap">Fiction, shown as illustration, not as evidence of real practice.</p>', ktxt='two clips, cut on the introduction')
# 16 NHS
slide('evidence', 'What changed in the NHS', 'S',
 H('One UK hospital: first names and <span class="b">approachability</span> went together.', 66) +
 '<div class="three"><div><b>2001</b>Bristol inquiry: a “club culture”; the environment did not make speaking out safe.</div><div><b>2013</b>#hellomynameis: a patient-doctor, Dr Kate Granger, asks staff to introduce themselves by name.</div><div><b>2020</b>One hospital survey: first names for <b>43%</b> of consultants; <b>71%</b> found those consultants more approachable.</div></div>' +
 P('One site, an association, not a cause. Bristol showed speaking up was unsafe; #hellomynameis asked staff to say their names. The NHS still shows first names, formal titles and different conventions.', 34, 400, 28) +
 '<p class="src">Learning from Bristol (2001); Granger #hellomynameis (BMJ 2015); Clin Med 2020, PMID 32675156.</p>')
# 4 chair (S, evidence)
slide('evidence', 'Behaviour follows design', 'S',
 H('A chair within three feet of the bed.', 74) +
 '<div class="bars"><div><span class="lab">With a chair</span><i style="width:63%"></i><b>38 of 60</b></div><div><span class="lab">Without</span><i class="lo" style="width:8%"></i><b>5 of 65</b></div></div>' +
 P('Doctors sat at the bedside in 38 of 60 encounters. Without it, 5 of 65. No increase in time spent.', 36, 400, 10) +
 P('If a chair can change how a clinician behaves, what else have we normalised, and what small design could change it back?', 38, 600, 24) + '<p class="src">Iyer et al., BMJ 2023.</p>')
# 17 level field + ask
slide('insight', 'A level field', 'S',
 H('What if everyone stated how they would like to be addressed?', 60) +
 '<div class="tags"><span>Dr Surname</span><span>Professor Surname</span><span>Mr / Ms</span><span>First name</span></div>' +
 P('Not to eliminate courtesy, but to <b>remove the apprehension of getting it wrong.</b> <b>My argument:</b> when a junior can say a name, asking “why?” costs less, so questions, accountability and conversation come easier.', 34, 400, 26) +
 '<p class="cap" style="color:var(--black)">One lever, not a cure for ragging or harassment. The evidence is association, and a form of address examines only one layer.</p>')
# 18 beyond words + my experience
slide('question', 'A note', 'S',
 H('This is my experience. <span class="r">Not everyone’s.</span>', 74) +
 P('The hierarchy survives through the logbook that needs a signature, the thesis that needs approval, the internal assessment, the surgical exposure a resident may control. We need transparent assessment, defined duties, and protection for those who raise legitimate concerns.', 33, 400, 22) +
 P('I am not speaking for everyone. I am talking about <b>the hierarchy that exists</b>, as I lived it.', 36, 400, 24))
# 19 close
slide('insight', 'The measure', 'S',
 H('Medicine requires authority. It does not require <u>unquestionability.</u>', 66) +
 P('The aim is not to make everyone equal in experience, designation or responsibility. It is to make everyone <b>equal in dignity.</b>', 38, 400, 30) +
 P('Perhaps the real measure of a healthy hierarchy is not how readily juniors stand when seniors enter, but how comfortably they can <b>sit, speak and question</b> in their presence.', 34, 400, 30), cls='t-black')
# 20 article link
slide('insight', 'Read the full article', 'S',
 '<p style="font-family:var(--serif);font-weight:600;font-size:84px;line-height:1.0;margin-top:80px">Read the full article, with every reference.</p>' +
 '<p class="sub" style="margin-top:40px;font-size:40px">“The embodied language of hierarchy”: reflections from 300+ days as a house surgeon.</p>' +
 f'<div style="margin:44px 0 0;background:#fff;color:var(--black);padding:26px 36px"><p class="lab" style="color:var(--grey)">Link in bio</p><p style="font-family:var(--mono);font-size:38px;font-weight:700;margin-top:8px">{URL}</p></div>', cls='t-black')

CSS = '''
.kind{position:absolute;left:var(--m);top:104px;font-family:var(--mono);font-size:17px;font-weight:700;letter-spacing:.08em;padding:3px 10px;background:var(--black);color:#fff;z-index:3}
.t-black .kind{background:#fff;color:var(--black)} .kind.V{background:var(--red)} .kind.M{background:var(--blue)}
.slide{padding-top:170px}
.clip{position:relative;margin-top:26px;border:6px solid var(--black);box-shadow:10px 10px 0 var(--black);background:#000;line-height:0}
.clip img{width:100%;display:block;max-height:560px;object-fit:cover}.clip.tall img{max-height:520px}
.clip .play{position:absolute;right:12px;top:12px;font-family:var(--mono);font-size:18px;font-weight:700;color:#fff;background:var(--red);padding:4px 10px;line-height:1.2}
.clip .ill{position:absolute;left:12px;top:12px;font-family:var(--mono);font-size:15px;font-weight:700;color:#fff;background:rgba(0,0,0,.7);padding:4px 8px;line-height:1.2}
.clip .lt{position:absolute;left:0;bottom:0;background:var(--black);color:#fff;font-size:20px;line-height:1.3;padding:8px 14px;max-width:100%}.clip .lt b{font-family:var(--mono)}.clip .lt span{opacity:.75}
.trio{display:flex;gap:14px;margin-top:24px}.trio .clip{flex:1;border-width:4px;box-shadow:6px 6px 0 var(--black)}.trio .clip img{height:330px;max-height:none}.trio.duo .clip img{height:400px}.trio.duo .clip .lt{font-size:17px}
.trio .clip .lt{font-size:14px;padding:5px 8px}.trio .clip .play{font-size:13px;right:6px;top:6px}
.clock{display:flex;align-items:center;gap:18px;margin-top:34px;font-family:var(--mono);font-size:30px;font-weight:700}.clock i{flex:1;height:26px;border:4px solid var(--black);display:block}.clock u{display:block;width:92%;height:100%;background:var(--red)}
.four{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}.four b{font-family:var(--serif);font-size:56px;font-weight:700;color:var(--red);padding:4px 18px;border:4px solid var(--red)}
.bars{margin-top:40px}.bars>div{position:relative;height:84px;margin-bottom:18px;background:#f2f2f2}.bars i{display:block;height:100%;background:var(--blue)}.bars i.lo{background:var(--red)}
.bars .lab{position:absolute;left:14px;top:8px;color:#fff;mix-blend-mode:difference}.bars b{position:absolute;right:16px;top:20px;font-family:var(--mono);font-size:36px}
.tangle{display:flex;margin-top:40px;height:200px}.tangle div{flex:1;padding:22px;font-family:var(--serif);font-size:40px;font-weight:600;color:#fff}.tangle small{display:block;font-family:var(--mono);font-size:19px;opacity:.8;margin-top:8px}
.tangle .a{background:var(--black);transform:skewX(-8deg) translateX(20px)}.tangle .b{background:var(--red);transform:skewX(-8deg) translateX(-20px)}
.tl{display:flex;gap:0;margin-top:34px;border-top:6px solid var(--blue)}.tl div{flex:1;padding:22px 14px 0 0;font-size:24px;line-height:1.3;position:relative}.tl div:before{content:"";position:absolute;left:0;top:-15px;width:24px;height:24px;background:var(--blue);border-radius:50%}
.tl b{display:block;font-family:var(--mono);font-size:44px;color:var(--blue);margin-bottom:6px}
.card{margin-top:24px;border:4px solid var(--blue);padding:20px 26px;font-family:var(--mono);font-size:24px;line-height:1.45;color:var(--blue)}.card b{font-size:42px;display:block}.card small{display:block;font-size:19px;opacity:.85}
.card.red{border-color:var(--red);color:var(--black);font-family:var(--sans);font-size:30px}.card.red b{display:inline;color:var(--red);font-size:64px;font-family:var(--serif)}.card.red small{color:var(--red);margin-top:8px;font-family:var(--mono)}
.log{margin-top:32px;border:4px solid var(--black);padding:16px 22px;font-family:var(--mono);font-size:36px;line-height:1.9}.log s{color:var(--black);text-decoration:none}.log em{color:var(--red);font-style:normal;border-bottom:4px dashed var(--red);display:inline-block;min-width:130px;margin-left:12px;color:transparent}
.bubbles{display:flex;flex-direction:column;gap:14px;margin-top:34px}.bubbles span{align-self:flex-end;background:var(--red);color:#fff;font-size:34px;padding:16px 26px;border-radius:30px 30px 4px 30px;max-width:80%}.bubbles span+span{align-self:flex-start;background:var(--black);border-radius:30px 30px 30px 4px}
.note{margin-top:44px;border:4px solid var(--black);padding:24px 30px;font-family:var(--serif);font-size:34px;line-height:1.3}
.ml{font-family:"Noto Sans Malayalam",var(--sans);font-size:44px;font-weight:600;line-height:1.5;margin-top:30px;color:var(--red);border-left:8px solid var(--red);padding-left:24px}
.split{display:flex;gap:0;margin-top:36px}.split div{flex:1;padding:28px;font-family:var(--serif);font-size:34px;line-height:1.2;border:4px solid var(--black)}.split .x{background:var(--red);color:#fff;border-color:var(--red)}.split .lab{display:block;margin-bottom:8px}
.pin{margin-top:34px;border-left:10px solid var(--blue);padding:8px 24px;font-size:30px;line-height:1.35}.pin b{display:block;font-family:var(--mono);font-size:26px;color:var(--blue);margin-bottom:6px}
.pull{display:flex;gap:16px;margin-top:26px}.pull div{flex:1;border:4px solid var(--blue);padding:16px 18px;font-size:26px;line-height:1.3}.pull b{display:block;font-family:var(--mono);font-size:34px;color:var(--blue)}.pull .c{border-style:dashed}
.pull{position:relative}.stamp{position:absolute;right:-6px;top:-70px;background:#fff;font-family:var(--mono);font-weight:700;font-size:44px;color:var(--red);border:6px solid var(--red);padding:6px 20px;transform:rotate(-8deg);opacity:.9}
.three{display:flex;gap:14px;margin-top:34px}.three>div{flex:1;border-top:8px solid var(--blue);padding-top:14px;font-size:26px;line-height:1.32}.three b{display:block;font-family:var(--mono);font-size:34px;color:var(--blue)}.three>div b b{display:inline;font-size:inherit}
.tags{display:flex;flex-wrap:wrap;gap:14px;margin-top:34px}.tags span{border:4px solid var(--black);padding:14px 24px;font-size:34px;font-weight:600;font-family:var(--serif)}
'''
import os
if os.environ.get('FINAL'): CSS += '.kind,.clip .play{display:none!important}'
body = '\n'.join(S); parts = body.split('@@N@@'); total = len(parts) - 1
body = ''.join(p + (f'{i + 1:02d} / {total:02d}' if i < total else '') for i, p in enumerate(parts))
FONT = '@font-face{font-family:"Noto Sans Malayalam";src:url(../../../../essays/fonts/noto-sans-malayalam.ttf)}'
open('slides.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BILMC 003 Vox carousel</title><link rel="stylesheet" href="../../../system/ledger.css"><style>{FONT}{CSS}</style></head><body>{body}</body></html>')
print(len(S), 'slides')
