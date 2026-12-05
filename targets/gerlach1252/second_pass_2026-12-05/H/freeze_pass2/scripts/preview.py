import sys
from PIL import Image, ImageDraw
s, out = sys.argv[1], sys.argv[2]
im = Image.open(f'img/full{s}.jpg').convert('RGB'); W, H = im.size
p = im.resize((W // 6, H // 6)); d = ImageDraw.Draw(p)
for y in range(0, H, 250):
    d.line((0, y // 6, 25, y // 6), fill='red'); d.text((27, y // 6 - 5), str(y), fill='red')
p.save(out, quality=80)
