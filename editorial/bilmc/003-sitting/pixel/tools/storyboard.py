from PIL import Image, ImageDraw, ImageFont
import textwrap
P = '/home/user/Medinn/editorial/bilmc/003-sitting/pixel/'
rows = [('s01-title', 'Six people, all standing. Colour code: red critique, black insight, blue evidence.'),
('s02-ward', 'A ward round at 2h 20m. The STAND bar is nearly empty; nobody sits.'),
('s03-reflex', 'A professor walks in. Sit or stand? Nobody gave a written rule.'),
('s04-honorific', 'Sir, Madam, Doctor, or just a name? The question before the question.'),
('s05-logbook', 'First-year logbook: "Dr." before the name, no "Sir" after. Reprimanded on paper.'),
('s06-roster', 'Asked about a duty roster; answered with "which college did you study at?"'),
('s07-class', 'Final-year class: jokes about my appearance, the room laughing, dignity draining.'),
('s07b-tear', 'Close-up. Four greys and one cyan tear.'),
('s08-gate', 'The signature gate. "Isn\'t it Sir who signs your logbook?" in Malayalam.'),
('s09-withheld', 'Signature withheld? Nobody has to say it; the possibility is enough.'),
('s10-entangled', 'Clinical role and human deference, tangled together.'),
('s11-fear', 'Fear and respect look alike. Only one lets you disagree.'),
('s12-survey87', 'Evidence: 87% of seniors expected "Sir" or "Madam" (240 students).'),
('s13-survey43', 'Evidence, UK: 43% first names, 71% more approachable.'),
('s14-asked', 'What if everyone stated how they would like to be addressed?'),
('s15-chair', 'Evidence: a chair near the bed. Seated in 38 of 60 encounters vs 5 of 65.'),
('s16-hope', 'Someone sits. Authority, without unquestionability.'),
('s18-note', 'A note: this is my experience, not everyone\'s. The hierarchy that exists.'),
('s17-save', 'Save point. Not yet.')]
red = {'s02-ward','s03-reflex','s05-logbook','s06-roster','s07-class','s07b-tear','s08-gate','s09-withheld','s10-entangled'}
blue = {'s12-survey87','s13-survey43','s15-chair'}
D = '/usr/share/fonts/truetype/dejavu/'
fb = ImageFont.truetype(D+'DejaVuSansMono-Bold.ttf', 26)
f = ImageFont.truetype(D+'DejaVuSans.ttf', 26)
ft = ImageFont.truetype(D+'DejaVuSansMono-Bold.ttf', 44)
W = 2080; cw = 960; gap = 60; ch = 396; rh = ch + 130
H = 200 + ((len(rows)+1)//2)*rh + 40
S = Image.new('RGB', (W, H), '#f4efe6'); d = ImageDraw.Draw(S)
d.text((60, 50), 'THE EMBODIED LANGUAGE OF HIERARCHY · STORYBOARD', font=ft, fill='#0B0B0B')
d.text((60, 115), 'Article 003, Before I Leave Medical College · Dr. Sidharth Narayanan', font=f, fill='#555')
for i, (k, c) in enumerate(rows):
    x = 60 + (i % 2)*(cw+gap); y = 200 + (i//2)*rh
    S.paste(Image.open(P+k+'.png').convert('RGB'), (x, y))
    col = '#E10600' if k in red else ('#0A47C2' if k in blue else '#0B0B0B')
    d.rectangle([x-4, y-4, x+cw+3, y+ch+3], outline=col, width=6)
    d.text((x, y+ch+14), f'{i+1:02d}', font=fb, fill=col)
    for j, l in enumerate(textwrap.wrap(c, 58)[:2]):
        d.text((x+60, y+ch+14+j*34), l, font=f, fill='#0B0B0B')
S.save('/home/user/Medinn/editorial/bilmc/003-sitting/carousel-px/export/bilmc-003-storyboard.png')
S.resize((W//2, H//2)).save('/tmp/claude-0/s/689323070176/scratchpad/sb_small.png')
print(S.size)
