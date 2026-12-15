"""Check the small head and descending bowl on 161v and 207v."""
from itertools import product
import csv
import gzip
import json
from pathlib import Path
import re
import sys

from bowl import POINTS
from code_context import BASE, literal

# Same strip origin convention as bowl.py. The last two are dotted ovals.
SITES = {
    ('f161v', 9, 29): (168, 1785, 1098),
    ('f207v', 9, 21): (216, 1554, 1678),
    **POINTS,
    ('f160r', 9, 23): (166, 3678, 1823),
    ('f207r', 2, 35): (215, 4148, 1154),
    ('f161v', 1, 1): (168, 581, 397),
    ('f207v', 22, 14): (216, 1298, 2758),
}


def check():
    lines = {}
    witnesses = []
    for path in sorted(BASE.glob('f*/lines.tsv')):
        folio = path.parent.name
        with path.open() as f:
            for row in csv.DictReader(f, delimiter='\t'):
                line = int(row['line'])
                signs = row['signs'].split()
                lines[folio, line] = signs
                text = literal(signs, int(folio.startswith('f2')))
                for m in re.finditer('fere', text):
                    witnesses.append((folio, line, m.start()+1, signs[m.start():m.end()]))
    for item in witnesses:
        print(*item)
    a = lines['f161v', 9][24:32]
    b = lines['f207v', 9][17:25]
    assert a[4] == b[3] == 'triangle-loop'
    assert any(w[-1] == ['b'] + a[5:] for w in witnesses)
    frames = (literal(a[4:], 0), literal(b, 1))
    assert literal(a[:4], 0) == 'fere' and frames == ('?ere', 'pre?aces')
    with gzip.open(BASE.parents[1] / 'lang/lexicons/fr.json.gz') as f:
        words = json.load(f)
    letters = []
    for frame in frames:
        hits = sorted(w for w in words if re.fullmatch(frame.replace('?', '[a-z]'), w))
        print(frame, hits)
        letters.append({w[frame.index('?')] for w in hits})
    assert set.intersection(*letters) == {'f'}
    return lines


def images(folder, lines):
    from PIL import Image, ImageDraw
    pages = {v: Image.open(folder / f'{v}.jpg').convert('L') for v in (166,168,215,216,217)}
    out = Image.new('L', (960, 600), 255)
    for k, ((f, line, pos), (v, x, y)) in enumerate(SITES.items()):
        label = lines[f, line][pos-1]
        page = pages[v]
        counts = []
        for dx, dy, threshold in product(range(-2, 3), range(-2, 3), (130,150,170)):
            counts.append(sum(any(page.getpixel((x+dx+i, y+dy+j)) < threshold
                                  for i in range(-4,13)) for j in range(38)))
        name = f'{f}.{line}.{pos}'
        print(name, label, min(counts), max(counts))
        tile = page.crop((x-66, y-24, x+44, y+66)).resize((220,180))
        left, top = k%4 * 240, k//4 * 200
        out.paste(tile, (left,top))
        ImageDraw.Draw(out).text((left,top+182), name, fill=0)
    out.save(folder / 'triangle-f.png')


if __name__ == '__main__':
    lines = check()
    if len(sys.argv) > 1:
        images(Path(sys.argv[1]), lines)
