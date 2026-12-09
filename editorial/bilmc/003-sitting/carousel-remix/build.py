# Article 003 remix: the same rooms, run on "Dr. Surname" and first names instead of Sir. Imagined scenes, original pixel art.
URL = 'medinn.in/bilmc/language-of-hierarchy'
def run(tag, label): return f'<div class="run"><span>Before I Leave Medical College · 003 · Remix</span><span class="tag {tag}">{label}</span></div>'
def foot(): return '<div class="foot"><div><b>Dr. Sidharth Narayanan</b> <span>· House Surgeon, GMC Kozhikode</span></div><div class="n">@@N@@</div></div>'
def plate(src, kind, scene, cls=''): return f'<div class="plate {cls} {kind}"><img class="px" src="../pixel/{src}.png" alt="{scene}"><span class="scene">&#9654; {scene}</span></div>'
def H(t, size=68): return f'<h2 class="h" style="margin-top:26px;font-size:{size}px;line-height:1.04">{t}</h2>'
def P(t, size=38, w=400, mt=18, col=''): return f'<p class="sub" style="font-size:{size}px;font-weight:{w};margin-top:{mt}px;{("color:" + col) if col else ""}">{t}</p>'
S = []
def pair(i, label, img, scene, h, lead, thumb, lived, tail=''):
    S.append(f'''<section class="slide" id="r{i:02d}">{run("evidence", label)}{H(h)}{P(lead, 38, 400, 16)}{plate(img, "evidence", scene)}
<div class="pair"><div class="plate thumb critique"><img class="px" src="../pixel/thumb-{thumb}.png" alt="As I lived it"><span class="scene">&#9654; AS I LIVED IT</span></div><p class="lived">{lived}</p></div>{tail}{foot()}</section>''')
S.append(f'''<section class="slide" id="r01">{run("evidence", "A remix")}{H('Same rooms. <span class="r">Different words.</span>', 84)}{P("What if doctors and residents addressed each other as Dr. Surname, or by first name, instead of Sir?", 42, 500, 22)}{plate("r06-names", "evidence", "SCENE · JUST THEIR NAME")}
{P("A remix of the scenes from my article. Original pixel art, imagined situations: nothing here is a clip from a film or a real person.", 32, 400, 52, "var(--grey)")}{foot()}</section>''')
S.append(f'''<section class="slide" id="r02">{run("insight", "Word origins")}{H("Where does “Sir” come from?", 78)}{P("Look at the words themselves.", 40, 400, 16)}{plate("r07-origins", "insight", "WORD ORIGINS")}
{P("<b>Sir</b> began as “older”. <b>Doctor</b> means “teacher”. <b>Resident</b> means “one who sits back”.", 40, 400, 52)}{P("None of them means “higher”.", 44, 600, 22)}<p class="src">Etymologies as given in standard English etymological dictionaries.</p>{foot()}</section>''')
pair(3, 'The ward round', 'r01-ward', 'WARD ROUND · REMIX', 'A seat, a first question, a name.', 'The attending is Dr. X. The junior sits on a stool and is asked, “What’s your read?”', 's02-ward', 'Two and a half hours on our feet. Nobody was inclined to sit.')
pair(4, 'The corridor', 'r02-corridor', 'THE CORRIDOR · REMIX', 'The professor walks in. Everyone says good morning.', 'Nobody stands up in alarm. “Morning, Dr. Y.” “Morning!”', 's03-reflex', 'Nobody gives a written instruction. Everyone knows to stand.')
pair(5, 'The logbook', 'r03-logbook', 'LOGBOOK TOWN · REMIX', '“Dr.” before the name is enough.', '“Nice notes.” “Thank you, Dr. Z.” That is the whole exchange.', 's05-logbook', 'I wrote “Dr.” before each name. I did not write “Sir” after it.')
pair(6, 'The roster', 'r04-roster', 'ROSTER HALL · REMIX', 'A question about the roster gets an answer about the roster.', '“Duty list, Dr. W?” “Sure. Here you go.”', 's06-roster', 'I asked about a duty schedule. I was asked which college I studied at.')
pair(7, 'The signature', 'r05-gate', 'SIGNATURE GATE · REMIX', 'A fair question gets a fair answer.', 'A junior resident: “Fair point. Let’s look at the duty list together.” The door stays open.', 's08-gate', '“Isn’t it Sir who has to sign your logbook? Why make an issue out of nothing?”')
S.append(f'''<section class="slide t-black" id="r08">{run("question", "A note")}{H("A word is not the whole answer.", 76)}{P("Changing a prefix will not by itself change who holds the signature or the marks.", 40, 400, 22)}
<div class="box">{P("What changes the dependency: <b>transparent assessment, defined duties, protection for those who question.</b>", 40, 400, 0)}</div>
{P("But a word is where it starts. It is the first thing a junior has to decide on every morning, and the cheapest thing to change.", 38, 400, 40)}{P("These scenes are imagined. I am not saying every hospital works the way I described, or that any single person is at fault. I am talking about the hierarchy that exists.", 30, 400, 30, "#bbb")}{foot()}</section>''')
S.append(f'''<section class="slide t-black" id="r09">{run("insight", "The article")}{plate("s17-save", "insight", "SAVE POINT · NOT YET")}
<p style="font-family:var(--serif);font-weight:600;font-size:76px;line-height:1.0;margin-top:70px">Want the full article, with every reference?</p>
<div style="margin:36px 0 0;background:#fff;color:var(--black);padding:26px 36px"><p class="lab" style="color:var(--grey)">Comment</p><p style="font-family:var(--mono);font-size:70px;font-weight:700;margin-top:4px;color:var(--red)">SIR</p><p style="font-family:var(--serif);font-size:32px;margin-top:6px">and I will send you the link.</p></div>
<p class="cap" style="margin-top:22px;font-size:26px;color:#fff;opacity:.8">Or read it at {URL}</p>{foot()}</section>''')
CSS = '''.plate{position:relative;width:960px;margin:26px -28px 0;border:6px solid var(--black);box-shadow:10px 10px 0 var(--black);background:#181425}
.plate.critique{border-color:var(--red);box-shadow:8px 8px 0 var(--red)}.plate.evidence{border-color:var(--blue);box-shadow:10px 10px 0 var(--blue)}
.t-black .plate{border-color:#fff;box-shadow:10px 10px 0 #444}
.plate img.px{display:block;width:100%;height:auto;image-rendering:pixelated}
.plate .scene{position:absolute;left:-6px;bottom:-34px;font-family:var(--mono);font-size:17px;font-weight:700;letter-spacing:.06em;color:#fff;background:var(--black);padding:5px 12px;max-width:940px}
.plate.critique .scene{background:var(--red)}.plate.evidence .scene{background:var(--blue)}.t-black .plate .scene{background:#fff;color:var(--black)}
.pair{display:flex;gap:30px;align-items:flex-start;margin-top:56px}.pair .plate.thumb{width:560px;margin:0 0 0 -28px;flex:none;border-width:4px}.pair .plate.thumb .scene{font-size:14px;bottom:-30px}
.lived{font-family:var(--serif);font-size:30px;line-height:1.2;color:var(--red);margin-top:6px}
.box{border:4px solid #fff;padding:22px 28px;margin-top:30px}.plate + p.sub{margin-top:50px!important}'''
body = '\n'.join(S); parts = body.split('@@N@@'); total = len(parts) - 1
body = ''.join(p + (f'{i + 1:02d} / {total:02d}' if i < total else '') for i, p in enumerate(parts))
open('slides.html', 'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BILMC 003 remix carousel</title><link rel="stylesheet" href="../../../system/ledger.css"><style>' + CSS + '</style></head><body>\n' + body + '\n</body></html>')
print(len(S), 'slides')
