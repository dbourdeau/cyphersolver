"""Measure the faint diagonal separating 4 from + in the first hand."""
import csv
import json
from pathlib import Path
from statistics import median
import sys

from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parent
# Same order as all the 4 and + signs in the named lines. Centres chosen by eye.
BLOCKS = [
    ('f160v', 167, 5, [[959,600],[1055,597],[547,699],[1580,707],[1907,706],[905,795],[1449,799],[551,904],[1293,903],[1594,1012]]),
    ('f161r', 167, 6, [[3113,448],[3662,435],[3139,529],[2781,618],[3345,622],[2643,711],[3552,709],[2638,794],[3534,788],[3656,793],[3001,887],[3712,882]]),
    ('f161v', 168, 11, [[849,417],[1893,419],[1460,507],[613,583],[1759,595],[1127,685],[1440,686],[1951,676],[1144,765],[1291,773],[1563,766],[745,847],[1286,856],[1341,940],[1587,943],[1886,935],[650,1031],[1228,1033],[1752,1029],[2082,1108],[760,1224],[697,1317]]),
]
TARGET = ('f161v', 9, 35)


def diagonal(im, x, y, step=2):
    """Largest median contrast against the darker of two flanking tracks."""
    def score(height, slope):
        differences = []
        for dx in range(-13, -4):
            cy = round(y - height - (dx + 11) * slope)
            u = x + dx
            darker = min(im.getpixel((u-step, cy-step)), im.getpixel((u+step, cy+step)))
            differences.append(darker - im.getpixel((u, cy)))
        return median(differences)
    return max(score(h, s) for h in range(2, 15) for s in (.45, .6, .75, .9, 1.05))


def check(folder):
    pages = {v: Image.open(folder / f'{v}.jpg').convert('L') for v in [167, 168]}
    assert pages[167].size == (4395, 3440) and pages[168].size == (4397, 3447)
    sheet = Image.new('L', (8*144, 6*158), 255)
    draw = ImageDraw.Draw(sheet)
    groups = {'4': [], '+': [], 'target': []}
    rows = {}
    count = 0
    for name, view, end, points in BLOCKS:
        with (BASE / name / 'lines.tsv').open() as f:
            rows[name] = {int(r['line']): r['signs'].split() for r in csv.DictReader(f, delimiter='\t')}
        sites = [(line, i, s) for line, signs in rows[name].items() if line <= end
                 for i, s in enumerate(signs, 1) if s in ('4', '+')]
        assert len(sites) == len(points)
        im = pages[view]
        for (line, i, sign), (x, y) in zip(sites, points):
            group = 'target' if (name, line, i) == TARGET else sign
            scores = [diagonal(im, x+u, y+v) for u in (-1, 0, 1) for v in (-1, 0, 1)]
            groups[group].append((min(scores), scores[4], max(scores)))
            label = f'{name}.{line}.{i}'
            print(label, sign, x, y, *groups[group][-1], 'offsets 1,3',
                  diagonal(im, x, y, 1), diagonal(im, x, y, 3))
            a, b = count % 8 * 144, count // 8 * 158
            tile = im.crop((x-32, y-32, x+32, y+32)).resize((128, 128))
            sheet.paste(tile, (a, b))
            draw.text((a, b+130), label, fill=0)
            count += 1
    sheet.save(folder / 'four-stroke.png')
    for name, triples in groups.items():
        print(name, len(triples), 'centre', min(t[1] for t in triples), max(t[1] for t in triples),
              'shifted', min(t[0] for t in triples), max(t[2] for t in triples))
    key = json.loads((BASE / 'key_hand1_v3.json').read_text())
    assert key['+'] == 'g'
    for seq in [rows['f160v'][2][:5], rows['f160v'][13][5:10],
                rows['f161v'][9][34:] + rows['f161v'][10][:2]]:
        print(seq, ''.join(key[t] for t in seq))
        assert ''.join(key[t] for t in seq) == 'auoir'


if __name__ == '__main__':
    check(Path(sys.argv[1]))
