from PIL import Image; import glob, os
D=os.path.dirname(os.path.abspath(__file__))+'/../plates/'
for f in sorted(glob.glob(D+'*.raw.png')):
    im=Image.open(f).convert('RGB').crop((0,0,1920,792)).resize((960,396),Image.NEAREST)
    im.save(f.replace('.raw.png','.png'))
print('cropped')
