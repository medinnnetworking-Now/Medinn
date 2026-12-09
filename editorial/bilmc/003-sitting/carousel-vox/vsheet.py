from PIL import Image
w, h, g = 432, 540, 14
s = Image.new('RGB', (4 * (w + g) + g, 3 * (h + g) + g), (154, 154, 154))
for r, v in enumerate('ABC'):
    for c in range(4):
        i = Image.open(f'variants/v-{v}{c + 1}.png').convert('RGB').resize((w, h))
        s.paste(i, (g + c * (w + g), g + r * (h + g)))
s.save('variants/looks-sheet.png')
print(s.size)
