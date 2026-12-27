"""python crop.py in.jpg out.jpg x0 y0 x1 y1 [rotate] [scale] [contrast]   Fractions of the page (0-1)."""
import sys
from PIL import Image, ImageOps, ImageEnhance
a = sys.argv; im = Image.open(a[1]); W, H = im.size
b = [float(x) for x in a[3:7]]; im = im.crop((int(b[0]*W), int(b[1]*H), int(b[2]*W), int(b[3]*H)))
if len(a) > 7 and float(a[7]): im = im.rotate(float(a[7]), expand=True)
s = float(a[8]) if len(a) > 8 else 1
im = im.resize((int(im.width*s), int(im.height*s)), Image.LANCZOS)
if len(a) > 9: im = ImageEnhance.Contrast(ImageOps.autocontrast(im.convert('L'), cutoff=1)).enhance(float(a[9]))
im.convert('RGB').save(a[2], quality=92); print(im.size)
