"""TAMIS v0.1, stage 1 ("Crible", the sieve): contact sheets of N thumbnails (default 48 = 8 x 6) built from a folder holding one volume's images.
Usage: python3 tamis_planches.py <image_folder> <output_folder> [N] [--pas-de-coupe] [--garder-vides]
  --pas-de-coupe   do not split double-page spreads into left (g) / right (d) halves
  --garder-vides   keep blank pages (by default, blank pages are dropped, but only on large images, see VIDE below)
Output: <output>/planche_XX.jpg + <output>/index.tsv (sheet, cell, view, file). The view number (taken from the file name) is printed in each cell.
Each image is cropped to the paper (scanner border removed), spreads are split, and contrast is stretched before thumbnailing."""
import os, sys, re
import numpy as np
from PIL import Image, ImageDraw, ImageOps, ImageFilter
SPLIT = '--pas-de-coupe' not in sys.argv
Image.MAX_IMAGE_PIXELS = 400_000_000
src, out = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 48
sys.argv = [a for a in sys.argv if a != '--pas-de-coupe']
cols = {48: 8, 24: 6, 12: 4, 6: 3}.get(N, 8)
os.makedirs(out, exist_ok=True)
fs = sorted(f for f in os.listdir(src) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.tif', '.tiff')) and not f.startswith('.'))
vue = lambda f: (re.findall(r'\d+', f) or ['?'])[0].lstrip('0') or '0'
cw = 1560 // cols; ch = int(cw * 1.35); rws = N // cols
idx = open(out + '/index.tsv', 'w'); idx.write('planche\tcase\tvue\tfichier\n')
def rogne(im):
    """Remove the black/white scanner border (background, ruler): keep the area whose brightness is that of paper."""
    a = np.asarray(im.resize((max(1, im.width // 8), max(1, im.height // 8))), np.float32)
    m = (a > 90) & (a < 245)
    r, c = np.where(m.mean(1) > .5)[0], np.where(m.mean(0) > .5)[0]
    if len(r) < 5 or len(c) < 5: return im
    return im.crop((c[0] * 8, r[0] * 8, (c[-1] + 1) * 8, (r[-1] + 1) * 8))
def encre(im):
    """Share of ink pixels (darker than the local background), margins excluded. Blank page ~0.015-0.025; written page >= 0.05."""
    w, h = im.size; im = im.crop((int(w * .12), int(h * .08), int(w * .88), int(h * .92)))
    im = im.resize((max(1, im.width // 3), max(1, im.height // 3)))
    a = np.asarray(im, np.float32); bg = np.asarray(im.filter(ImageFilter.MedianFilter(15)), np.float32)
    return float(((bg - a) > 35).mean())
VIDE = 0.028; vides = []  # calibrated on pages >= 1200 px wide only; below that every page is kept: at ~600 px a page written in pale ink can score 0.0007 and would be lost
cases = []
for f in fs:
    try:
        im = Image.open(os.path.join(src, f)); im.draft('L', (1600, 1600)); im = rogne(im.convert('L'))
    except Exception as e:
        print('error', f, e); continue
    if SPLIT and im.width > 1.15 * im.height:          # double-page spread -> two pages
        h = im.width // 2
        cs = [(f, vue(f) + 'g', im.crop((0, 0, h, im.height))), (f, vue(f) + 'd', im.crop((h, 0, im.width, im.height)))]
    else: cs = [(f, vue(f), im)]
    for c in cs:
        if '--garder-vides' not in sys.argv and c[2].width >= 1200 and encre(c[2]) < VIDE: vides.append(c)
        else: cases.append(c)
fs = cases
for k in range(0, len(fs), N):
    P = Image.new('L', (cw * cols, ch * rws), 255); d = ImageDraw.Draw(P)
    for i, (f, v, im) in enumerate(fs[k:k + N]):
        im = ImageOps.autocontrast(im.copy(), cutoff=1); im.thumbnail((cw - 6, ch - 22))
        x, y = (i % cols) * cw, (i // cols) * ch
        P.paste(im, (x + 3, y + 20)); d.text((x + 4, y + 3), '%d  v%s' % (i + 1, v), fill=0)
        d.rectangle([x, y, x + cw - 1, y + ch - 1], outline=160)
        idx.write('%d\t%d\t%s\t%s\n' % (k // N + 1, i + 1, v, f))
    P.save(out + '/planche_%02d.jpg' % (k // N + 1), quality=85)
for f, v, _ in vides: idx.write('0\t0\t%s\t%s\n' % (v, f))
print('blank pages dropped', len(vides))
print('sheets', (len(fs) + N - 1) // N, 'views', len(fs))
