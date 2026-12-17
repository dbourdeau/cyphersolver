"""Fetch 1876 codebook page images (NARA T1171 roll 1) for given groups and make one montage of the rows around each entry.
Usage: python3 cb_montage.py <img_dir> <out.jpg> label:group ...   (image file = page-3 up to page 368, page-2 from 384)"""
import sys, os, time, subprocess
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]
UA = 'HistoricalCiphersResearchScript/1.0 (slow, single-thread archival research)'
bands = []
for arg in sys.argv[3:]:
    lab, g = arg.rsplit(':', 1); p, e = int(g[:3]), int(g[3:])
    img = p - 3 if p <= 368 else p - 2
    fn = os.path.join(d, 'T1171-01-%04d.jpg' % img)
    if not os.path.exists(fn):
        subprocess.run(['curl', '-s', '-A', UA, '-o', fn, 'https://catalog.archives.gov/medialz/dc-metro/rg-059/2034503/T1171/T1171-01/T1171-01-%04d.jpg' % img]); time.sleep(3)
    im = Image.open(fn); W, H = im.size
    x0, x1 = (0.07, 0.50) if e < 50 else (0.50, 0.93)
    y = 0.165 + (e % 50 + 1.3) * (0.84 - 0.165) / 50
    c = im.crop((int(x0 * W), int((y - 0.035) * H), int(x1 * W), int((y + 0.035) * H)))
    c = c.resize((760, int(c.size[1] * 760 / c.size[0])))
    lab_im = Image.new('RGB', (760, 26), 'white'); ImageDraw.Draw(lab_im).text((5, 5), '%s  group %s = page %d entry %02d (image %04d)' % (lab, g, p, e, img), fill='black')
    bands += [lab_im, c.convert('RGB')]
Hs = sum(b.size[1] for b in bands); M = Image.new('RGB', (760, Hs), 'white'); y = 0
for b in bands: M.paste(b, (0, y)); y += b.size[1]
M.save(out, quality=85); print(out, M.size)
