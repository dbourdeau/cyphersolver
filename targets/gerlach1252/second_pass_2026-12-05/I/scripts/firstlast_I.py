"""firstlast_I.py <out> <page> ...: the first and the last line strip of each page (from linemap_I.json), half-size, stacked and
captioned with the BLIND tokens of L01 and the last line, to check the line map at the frame rules on every scan."""
import sys, json
from PIL import Image, ImageDraw
W = '/home/claude/gsp/I'; M = json.load(open(f'{W}/linemap_I.json'))
B = {}
for r in open(f'{W}/first_pass/BLIND.tsv').readlines()[1:]:
    f = r.rstrip('\n').split('\t')
    if len(f) > 2: B[(f[0], f[1])] = f[2]
parts = []; reg = open(f'{W}/crops/regions.tsv', 'a')
for P in sys.argv[2:]:
    s = [k for k, v in M.items() if v['page'] == P][0]; m = M[s]; im = Image.open(f'{W}/img/full{s}.jpg').convert('L')
    Ls = list(m['lines']); 
    for L in (Ls[0], Ls[-1]):
        y = m['lines'][L]; box = (m['x0'], y - 80, m['x1'], y + 80)
        parts.append((f'p.{P} {L}: {B[(P, L)][:110]}', im.crop(box).resize(((box[2]-box[0])//2, 80))))
        reg.write(f'crop_I_{sys.argv[1]}.png\t{s}\t{box[0]},{box[1]},{box[2]-box[0]},160\tp.{P} {L} first/last check\n')
Wd = max(p.width for _, p in parts); H = sum(p.height + 16 for _, p in parts)
c = Image.new('L', (Wd, H), 255); d = ImageDraw.Draw(c); yy = 0
for t, p in parts: d.text((4, yy + 2), t, fill=0); yy += 16; c.paste(p, (0, yy)); yy += p.height
c.save(f'{W}/crops/crop_I_{sys.argv[1]}.png'); print(c.size)
