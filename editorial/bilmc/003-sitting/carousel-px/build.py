# Article 003 pixel-storyboard carousel. Each slide: heading, a lead line, the pixel scene, then the rest of the words and (on most slides) a close-up strip of the characters.
URL = 'medinn.in/bilmc/language-of-hierarchy'
def run(tag, label): return f'<div class="run"><span>Before I Leave Medical College · 003</span><span class="tag {tag}">{label}</span></div>'
def foot(): return '<div class="foot"><div><b>Dr. Sidharth Narayanan</b> <span>· House Surgeon, GMC Kozhikode</span></div><div class="n">@@N@@</div></div>'
def fig(src, kind, scene, alt, cls=''): return f'<div class="plate {cls} {kind}"><img class="px" src="../pixel/{src}.png" alt="{alt}"><span class="scene">&#9654; {scene}</span></div>'
def H(t, size=70): return f'<h2 class="h" style="margin-top:26px;font-size:{size}px;line-height:1.04">{t}</h2>'
def P(t, size=38, w=400, mt=18, col=''): return f'<p class="sub" style="font-size:{size}px;font-weight:{w};margin-top:{mt}px;{("color:" + col) if col else ""}">{t}</p>'
S = []
def slide(i, tag, label, img, kind, scene, alt, h, hs, lead, body='', strip=None, cls=''):
    import re
    if strip:
        shrink = lambda m: f'font-size:{int(m.group(1)) - 4}px'
        lead = re.sub(r'font-size:(\d+)px', shrink, lead); body = re.sub(r'font-size:(\d+)px', shrink, body); hs -= 6
    st = fig('detail-' + strip[0], kind, strip[1], 'Close-up of the same scene: the people in it', 'strip') if strip else ''
    S.append(f'<section class="slide {cls}" id="p{i:02d}">{run(tag, label)}{H(h, hs)}{lead}{fig(img, kind, scene, alt)}{body}{st}{foot()}</section>')

slide(1, 'insight', 'Article 003', 's01-title', 'insight', 'THE STORYBOARD · SIX PEOPLE, ALL STANDING', 'Pixel scene: six figures in white coats standing in a row beside a tall senior in a long coat',
 'The embodied language of <span class="r">hierarchy.</span>', 92,
 P('Sir. Madam. Doctor Sir. What are we really saying?', 44, 500, 24),
 P('A pixel storyboard of the essay. Reflections from 300+ days as a house surgeon.', 32, 400, 70, 'var(--grey)') +
 '<div class="lab" style="display:flex;gap:30px;font-size:21px;margin-top:28px"><span><b style="color:var(--red)">■ Red</b> a critique</span><span><b>■ Black</b> an insight</span><span><b style="color:var(--blue)">■ Blue</b> the evidence</span></div>')
slide(2, 'question', 'Where it began', 's02-ward', 'critique', 'SCENE 01 · WARD ROUND HALL · 2:20 / 2:30', 'Pixel scene: a ward round, doctors standing around a bed, the STAND bar almost empty',
 'I stood for over two and a half hours on a ward round.', 66,
 P('Nobody around me was inclined to sit. My discomfort was not really about my legs.', 38, 400, 16),
 P('I had stumbled upon something much larger: <b>the many layers of hierarchy</b> in medical education.', 38, 400, 36), ('s02-ward', 'CLOSE-UP · THE ONES WHO STAND'))
slide(3, 'critique', 'The unwritten rules', 's03-reflex', 'critique', 'SCENE 02 · THE CORRIDOR · SIT OR STAND?', 'Pixel scene: three juniors on a bench, a prompt asking SIT or STAND as a professor walks in',
 'Nobody gives us a written instruction.', 72,
 P('Nobody announces that a professor’s arrival requires everyone to stand.', 38, 400, 16),
 P('It is taught through <b>observation, correction, reprimand and repetition</b>, until we stop asking why.', 38, 400, 36), ('s03-reflex', 'CLOSE-UP · THREE JUNIORS, ONE REFLEX'))
slide(4, 'insight', 'The honorific', 's04-honorific', 'insight', 'SCENE 07 · THE QUESTION BEFORE THE QUESTION', 'Pixel scene: a menu offering Sir, Madam, Doctor, Just their name, with a junior and a senior either side',
 'Sir. Madam. Doctor Sir. Doctor Ma’am.', 74,
 P('There is nothing inherently wrong with them. Courtesy matters.', 40, 400, 16),
 P('But there is a difference between <b>choosing</b> to address someone respectfully and <b>feeling compelled</b> to, because the consequences of not doing so may be unpleasant.', 38, 400, 40))
slide(5, 'critique', 'What happened to me · 1', 's05-logbook', 'critique', 'SCENE 03 · LOGBOOK TOWN · FIRST YEAR, ANATOMY', 'Pixel scene: an open logbook with Dr. written before each name and a red mark where Sir is missing',
 'I wrote “Dr.” before each name. I did not write “Sir” after it.', 62,
 P('A professor called me back from my hostel in the afternoon, pointed at the entry, and asked what was wrong with it.', 36, 400, 14),
 P('I was reprimanded for not showing enough respect <span class="r">on paper.</span>', 38, 600, 30), ('s05-logbook', 'CLOSE-UP · A FIRST-YEAR STUDENT AND A SKELETON'))
slide(6, 'critique', 'What happened to me · 2', 's06-roster', 'critique', 'SCENE 04 · ROSTER HALL · OBSTETRICS', 'Pixel scene: a duty roster full of question marks while a professor answers with two bubbles: which college, are you an FMG',
 'I asked about a duty schedule. I was asked <span class="r">which college I studied at.</span>', 60,
 P('And whether I was an FMG, insinuating that a student educated here would never talk back.', 36, 400, 14),
 P('A question about a schedule became a question about my background and standing.', 36, 400, 30, 'var(--grey)'), ('s06-roster', 'CLOSE-UP · THE QUESTIONER AND THE ONE ASKED'))
slide(7, 'critique', 'What happened to me · 3', 's07-class', 'critique', 'SCENE 05 · THE CLASS · FINAL YEAR, MEDICINE', 'Pixel scene: a classroom of seated students laughing while a professor points; the DIGNITY bar is almost empty',
 'The jokes about my appearance continued. <span class="r">In front of the group.</span>', 60,
 P('Body shaming, by a professor, in my final year. The comments went on despite my visible discomfort.', 36, 400, 14),
 P('There is a difference between correcting someone and diminishing them.', 38, 600, 30), ('s07-class', 'CLOSE-UP · THE ROOM, LAUGHING'))
slide(8, 'critique', 'What happened to me · 3', 's07b-tear', 'critique', 'SCENE 05 · THE CLASS · THE ROOM GOES QUIET', 'Pixel close-up: the hero in four grey colours with a single cyan tear',
 'I remember sitting there with tears rolling down my face.', 64,
 P('While it went on in front of everyone.', 42, 400, 18),
 P('I do not say this to suggest every professor behaves this way. Many invest deeply in their students.', 32, 400, 36, 'var(--grey)'))
slide(9, 'critique', 'The signature', 's08-gate', 'critique', 'SCENE 06 · SIGNATURE GATE · THE UNWRITTEN RULE', 'Pixel scene: a boss fight against a gate stamped SIR; a junior resident speaks a Malayalam line',
 '“Isn’t it Sir who has to sign your logbook? Why make an issue out of nothing?”', 54,
 P('A junior resident, when I questioned a house surgeon’s undocumented duties.', 36, 400, 14),
 P('It was used as <b>a tool to silence my dissent.</b>', 40, 400, 30), ('s08-gate', 'CLOSE-UP · THE ONE WHO QUESTIONED'))
slide(10, 'insight', 'Dependency', 's09-withheld', 'critique', 'SCENE 06 · SIGNATURE WITHHELD?', 'Pixel scene: the gate boss announces signature withheld; the STAND bar drops',
 'Nobody needs to say, “I will refuse to sign.”', 68,
 P('The possibility is enough to change behaviour.', 42, 600, 16),
 P('When you depend on someone for something important, <b>the freedom to disagree is not equal.</b>', 38, 400, 40))
slide(11, 'critique', 'Inherited hierarchy', 's10-entangled', 'critique', 'SCENE 02 · ROLE + DEFERENCE = ENTANGLED', 'Pixel scene: the corridor again, with red chains tangled between role and deference',
 'Medicine needs hierarchy. But something else has become <span class="r">entangled</span> with it.', 58,
 P('A hierarchy of clinical responsibility has become entangled with a hierarchy of human deference.', 36, 400, 14),
 P('A person may carry greater clinical responsibility <b>without possessing greater human worth.</b>', 38, 400, 36))
slide(12, 'insight', 'The takeaway', 's11-fear', 'insight', 'SCENE 08 · TWO ROOMS, ONE PICTURE', 'Pixel scene: two identical rooms split in two, one labelled fear and one respect',
 'Do not mistake our <u style="text-decoration-thickness:6px;text-underline-offset:8px">fear</u> for respect.', 68,
 P('They can look alike: silence, formal language, standing when a senior enters.', 38, 400, 16),
 P('But respect allows disagreement. <b>Fear makes you calculate the cost of speaking.</b>', 40, 400, 40))
slide(13, 'evidence', 'The evidence', 's12-survey87', 'evidence', 'SCENE 07 · THE SURVEY CARD', 'Pixel scene: a blue evidence card, 240 students asked, 87 percent of seniors expected Sir or Madam',
 '87% of seniors expected juniors to say “Sir” or “Madam”.', 62,
 P('In a survey of 240 students at a South Indian medical college.', 38, 400, 14),
 P('It does not show that honorifics cause ragging, but misused seniority remains a live problem.', 36, 400, 36) + '<p class="src">Nallapu, SE Asian J Med Educ 2013.</p>')
slide(14, 'evidence', 'The evidence', 's13-survey43', 'evidence', 'SCENE 10 · INDUCTION HALL · THE UK SURVEY', 'Pixel scene: six people with name tags and a blue evidence card, 43 percent first-name, 71 percent more approachable',
 'In the UK, respect and first names coexist.', 68,
 P('Junior doctors addressed 43% of consultants by first name, and 71% saw those consultants as more approachable.', 36, 400, 14),
 P('The survey cannot show cause. It does show that courtesy and informality can sit in the same room.', 36, 400, 36) + '<p class="src">Graham and Messer, Clin Med 2020: 410 junior doctors, single centre.</p>')
slide(15, 'insight', 'What if we simply asked?', 's14-asked', 'insight', 'SCENE 10 · HOW WOULD YOU LIKE TO BE ADDRESSED?', 'Pixel scene: six name tags each stating a preferred form of address',
 'What if everyone stated how they would like to be addressed?', 62,
 P('Dr Surname. Professor Surname. Mr or Ms. First name.', 38, 400, 14),
 P('Not to eliminate courtesy: <b>to remove the apprehension of getting it wrong.</b>', 38, 400, 34) + P('It examines only one layer. Transparent assessment, defined duties and protection for those who question loosen the dependency.', 30, 400, 16, 'var(--grey)'), ('s14-asked', 'CLOSE-UP · SIX PEOPLE, SIX CHOICES'))
slide(16, 'evidence', 'Back to the chair', 's15-chair', 'evidence', 'SCENE 09 · THE BEDSIDE · ITEM GET: FOLDING CHAIR', 'Pixel scene: a bedside with a blue folding chair and an evidence card, 38 of 60 versus 5 of 65 encounters seated',
 'Behaviour follows design.', 76,
 P('Chair within three feet of the bed: doctors sat in 38 of 60 encounters. Without it, 5 of 65.', 36, 400, 14),
 P('If a chair can change how a clinician acts, what else have we normalised in the design of our hospitals?', 32, 400, 20) + '<p class="src">Iyer et al., BMJ 2023: a single-hospital randomised trial.</p>', ('s15-chair', 'CLOSE-UP · THE BEDSIDE'))
slide(17, 'insight', 'The measure', 's16-hope', 'insight', 'SCENE 09 · SOMEONE SITS', 'Pixel scene: the hero seated on the blue chair beside the bed, the patient looking on',
 'Medicine requires authority. It does not require <u style="text-decoration-thickness:6px;text-underline-offset:8px">unquestionability.</u>', 58,
 P('The purpose is not to make everyone equal in experience or responsibility.', 38, 400, 14),
 P('It is to make everyone <b>equal in dignity.</b>', 44, 600, 34), cls='t-black')
slide(18, 'question', 'A note', 's18-note', 'insight', 'SCENE 10 · A ROOM OF DIFFERENT PEOPLE', 'Pixel scene: six different people in a hall, smiling',
 'This is my experience. Not everyone’s.', 76,
 P('I am not speaking for everyone. I do not say every professor, senior or hospital behaves this way.', 38, 400, 16),
 P('I am talking about <b>the hierarchy that exists</b>, as I lived it, and what I think a medical college could do about it.', 38, 400, 36), ('s18-note', 'CLOSE-UP · ANYONE CAN BE IN THIS ROOM'))
S.append(f'''<section class="slide t-black" id="p19">{run("insight", "Read the full article")}{fig("s17-save", "insight", "SAVE POINT · NOT YET", "Pixel scene: the hero sits beside a door at night with a save menu")}
<p style="font-family:var(--serif);font-weight:600;font-size:76px;line-height:1.0;margin-top:70px">Want the full article, with every reference?</p>
<div style="margin:36px 0 0;background:#fff;color:var(--black);padding:26px 36px"><p class="lab" style="color:var(--grey)">Comment</p><p style="font-family:var(--mono);font-size:70px;font-weight:700;margin-top:4px;color:var(--red)">SIR</p><p style="font-family:var(--serif);font-size:32px;margin-top:6px">and I will send you the link.</p></div>
<p class="cap" style="margin-top:22px;font-size:26px;color:#fff;opacity:.8">Or read it at {URL}</p>{foot()}</section>''')
CSS = '''.plate{position:relative;width:960px;margin:26px -28px 0;border:6px solid var(--black);box-shadow:10px 10px 0 var(--black);background:#181425}
.plate.critique{border-color:var(--red);box-shadow:10px 10px 0 var(--red)}.plate.evidence{border-color:var(--blue);box-shadow:10px 10px 0 var(--blue)}
.t-black .plate{border-color:#fff;box-shadow:10px 10px 0 #444}.t-black .plate.critique{border-color:var(--red-on-black)}
.plate img.px{display:block;width:960px;height:auto;image-rendering:pixelated}
.plate .scene{position:absolute;left:-6px;bottom:-34px;font-family:var(--mono);font-size:17px;font-weight:700;letter-spacing:.06em;color:#fff;background:var(--black);padding:5px 12px;max-width:940px}
.plate.critique .scene{background:var(--red)}.plate.evidence .scene{background:var(--blue)}.t-black .plate .scene{background:#fff;color:var(--black)}
.plate.strip{margin-top:40px;border-width:4px;box-shadow:6px 6px 0 var(--black)}.plate.strip.critique{box-shadow:6px 6px 0 var(--red)}.plate.strip.evidence{box-shadow:6px 6px 0 var(--blue)}
.plate.strip .scene{font-size:15px;bottom:-30px}
.plate + p.sub{margin-top:46px!important}'''
body = '\n'.join(S); parts = body.split('@@N@@'); total = len(parts) - 1
body = ''.join(p + (f'{i + 1:02d} / {total:02d}' if i < total else '') for i, p in enumerate(parts))
open('slides.html', 'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BILMC 003 pixel carousel</title><link rel="stylesheet" href="../../../system/ledger.css"><style>@font-face{font-family:"Noto Sans Malayalam";src:url(../../../../essays/fonts/noto-sans-malayalam.ttf);unicode-range:U+0D00-0D7F,U+200C-200D}' + CSS + '</style></head><body>\n' + body + '\n</body></html>')
print(len(S), 'slides')
