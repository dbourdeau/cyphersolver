import sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, '')
s = sys.argv[1]; pk = list(map(int, sys.argv[2].split(',')))
im = Image.open(f'/home/claude/gsp/J/img/full{s}.jpg').convert('RGB')
W, H = im.size; im = im.resize((W // 4, H // 4)); d = ImageDraw.Draw(im)
for i, y in enumerate(pk):
    d.line((0, y // 4, 60, y // 4), fill='red', width=2); d.text((2, y // 4 - 12), str(i), fill='red')
im.crop((0, 120, W // 4, 1140)).save(f'/home/claude/gsp/J/tmp/ov{s}.jpg', quality=80)
