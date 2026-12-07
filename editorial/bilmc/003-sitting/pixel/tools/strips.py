"""Close-up strips: crop a 240x48 window (in 320x180 game pixels) out of a clean plate and enlarge it exactly 4x -> 960x240."""
import json, sys
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else 'plates'
BOX = {  # name: (x, y)  of the 240x48 window
    's02-ward': (24, 62), 's03-reflex': (0, 74), 's05-logbook': (62, 66), 's06-roster': (50, 62), 's07-class': (16, 74),
    's08-gate': (0, 70), 's18-note': (0, 62), 's15-chair': (20, 66), 's14-asked': (0, 83), 's10-entangled': (0, 74),
}
for n, (x, y) in BOX.items():
    im = Image.open(f'plates/{n}.raw.png').convert('RGB').resize((320, 180), Image.NEAREST)
    im.crop((x, y, x + 240, y + 48)).resize((960, 192), Image.NEAREST).save(f'{OUT}/detail-{n}.png')
print('strips', len(BOX))
