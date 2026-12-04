"""zoom.py <page> <L> <f0-f1> <name> [scale] [half]: crop of a line at fractions f0-f1 of the text column; saves crops/crop_<name>.png
(full res, region logged) and a scaled viewing jpg crops/z_<name>.jpg"""
import sys, json
from PIL import Image
PG = {'50':'0053','51':'0054','52':'0055','53':'0056','54':'0057','55':'0058','56':'0059','57':'0060','68':'0061','69':'0062'}
page, L, fr, name = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
sc = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0; half = int(sys.argv[6]) if len(sys.argv) > 6 else 100
s = PG[page]; m = json.load(open('linemap.json'))[s]; x0, x1 = m['x']
f0, f1 = map(float, fr.split('-')); a, b = int(x0 + f0 * (x1 - x0)), int(x0 + f1 * (x1 - x0))
y = m['centres'][int(L[1:]) - 1]
c = Image.open(f'img/full{s}.jpg').convert('RGB').crop((a, y - half, b, y + half)); c.save(f'crops/crop_{name}.png')
open('crops/regions.tsv', 'a').write(f'crops/crop_{name}.png\t{s}\t{a},{y-half},{b-a},{2*half}\n')
v = c.resize((int(c.width * sc), int(c.height * sc))); from PIL import ImageDraw; d = ImageDraw.Draw(v)
k = int(f0 * 100) // 2 * 2 + 2
while k / 100 < f1:
    xx = int((k / 100 - f0) / (f1 - f0) * v.width); d.line((xx, 0, xx, 10), fill='blue', width=2); d.text((xx + 2, 0), str(k), fill='blue'); k += 2
v.save(f'crops/z_{name}.jpg', quality=90); print(c.size)
