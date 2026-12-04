"""view.py <page> <L01,L04,...> [half] : save each line as crops/crop_p<page>_<L>.png (full res, IIIF region logged in
crops/regions.tsv) and a viewing composite crops/v_<page>_<first>.jpg; print tokens with marks.
Marks: token? = doubt-marked; *token = sign tied to a judged E/N letter (with the letter)."""
import sys, json, os
from PIL import Image, ImageDraw
PG = {'50':'0053','51':'0054','52':'0055','53':'0056','54':'0057','55':'0058','56':'0059','57':'0060','68':'0061','69':'0062'}
page, lines = sys.argv[1], sys.argv[2].split(',')
half = int(sys.argv[3]) if len(sys.argv) > 3 else 100
s = PG[page]; m = json.load(open('linemap.json'))[s]; x0, x1 = m['x']
im = Image.open(f'img/full{s}.jpg').convert('RGB')
B = {(r.split('\t')[0], r.split('\t')[1]): r.rstrip('\n').split('\t') for r in open('ref/BLIND.tsv', encoding='utf-8')}
J = {(r.split('\t')[0].replace('p.', ''), r.split('\t')[1]): r.split('\t')[2] for r in open('ref/judge.tsv', encoding='utf-8')}
SL = [r.rstrip('\n').split('\t') for r in open('slips_G.tsv', encoding='utf-8')][1:]
parts = []
reg = open('crops/regions.tsv', 'a')
for L in lines:
    y = m['centres'][int(L[1:]) - 1]
    box = (x0, y - half, x1, y + half)
    c = im.crop(box); fn = f'crops/crop_p{page}_{L}.png'; c.save(fn)
    reg.write(f'{fn}\t{s}\t{x0},{y-half},{x1-x0},{2*half}\n')
    lab = Image.new('RGB', (c.width, 34), 'white'); dl = ImageDraw.Draw(lab); dl.text((6, 8), f'p.{page} {L} scan {s} y={y}', fill='red')
    for k in range(1, 20):
        xx = int(c.width * k / 20); dl.line((xx, 22, xx, 34), fill='blue', width=3); dl.text((xx + 3, 2), f'{k*5}', fill='blue')
    parts += [lab, c]
    toks = B[(page, L)][2].split(); marks = {}
    for r in SL:
        if r[0] == page and r[1] == L and r[4]:
            marks[int(r[4])] = r[5] + r[6]
    print(f'{L}: ' + ' '.join((f'*{t}[{marks[i]}]' if i in marks else t) + f'' for i, t in enumerate(toks)))
    print(f'     judge: {J.get((page, L), "")}' + (f'   note: {B[(page, L)][4]}' if len(B[(page, L)]) > 4 and B[(page, L)][4] else ''))
H = sum(p.height for p in parts); S = Image.new('RGB', (x1 - x0, H), 'white'); yy = 0
for p in parts: S.paste(p, (0, yy)); yy += p.height
sc = float(os.environ.get('SC', '0.72')); S = S.resize((int(S.width * sc), int(S.height * sc)))
S.save(f'crops/v_{page}_{lines[0]}.jpg', quality=88)
