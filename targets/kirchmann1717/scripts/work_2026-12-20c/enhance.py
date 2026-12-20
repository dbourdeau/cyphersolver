"""enhance.py SRC OUT x0 y0 x1 y1 [scale] : crop a box (pixels of the frame, or fractions 0-1) and write a sheet of views
of it side by side, top to bottom: enlarged (nearest), enlarged (bicubic), contrast stretched, gamma 0.5, gamma 2,
thresholds at 25%, 50%, 75% of the ink-paper range. scale default 5. No marks are drawn."""
import sys
from PIL import Image, ImageOps
src, out = sys.argv[1], sys.argv[2]; b = [float(v) for v in sys.argv[3:7]]; k = int(sys.argv[7]) if len(sys.argv) > 7 else 5
im = Image.open(src).convert('L')
if all(v <= 1 for v in b): b = [b[0]*im.width, b[1]*im.height, b[2]*im.width, b[3]*im.height]
c = im.crop(tuple(int(v) for v in b)); W, H = c.width*k, c.height*k
lo, hi = min(c.getdata()), max(c.getdata())
views = [c.resize((W, H), Image.NEAREST), c.resize((W, H), Image.BICUBIC), ImageOps.autocontrast(c, cutoff=1).resize((W, H), Image.BICUBIC),
         c.point(lambda v: int(255*((v/255)**0.5))).resize((W, H), Image.BICUBIC), c.point(lambda v: int(255*((v/255)**2))).resize((W, H), Image.BICUBIC)]
for f in (0.25, 0.5, 0.75):
    t = lo + f*(hi - lo); views.append(c.point(lambda v, t=t: 0 if v < t else 255).resize((W, H), Image.NEAREST))
sheet = Image.new('L', (W, H*len(views) + 6*len(views)), 128)
for i, v in enumerate(views): sheet.paste(v, (0, i*(H + 6)))
sheet.save(out, quality=92); print(out, sheet.size)
