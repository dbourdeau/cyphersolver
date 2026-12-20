"""python strip.py <man> <out> <w> img:x0,y0,x1,y1 ... : stack fractional crops of images, each at full width w (before crop)."""
import sys, os
from PIL import Image, ImageDraw
from rik_common import SP, img
man, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3]); cs = []
for a in sys.argv[4:]:
    i, r = a.split(':'); x0, y0, x1, y1 = map(float, r.split(','))
    im = img(man, int(i), w); W, H = im.size
    c = im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H))).convert('L')
    d = ImageDraw.Draw(c); d.rectangle([0,0,50,14], fill=255); d.text((2,2), i, fill=0); cs.append(c)
mw = max(c.size[0] for c in cs); o = Image.new('L', (mw, sum(c.size[1] for c in cs)+4*len(cs)), 120); y = 0
for c in cs: o.paste(c, (0, y)); y += c.size[1]+4
p = os.path.join(SP, out); o.save(p, quality=85); print(p, o.size)
