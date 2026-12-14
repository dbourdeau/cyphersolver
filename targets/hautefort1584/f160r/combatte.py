"""Compare D and 8 on 160r and the annotations above selected signs."""
import csv
import json
from pathlib import Path
import sys
from PIL import Image, ImageDraw

# Folio, line, sign, view and centre of the annotation at half scale.
sites = [
    ('160r', 16, 7, 166, 2749, 2590),
    ('158r', 1, 12, 164, 3131, 420),
    ('158v', 8, 21, 165, 1552, 1004),
    ('160v', 10, 20, 167, 1721, 1454),
    ('160v', 10, 25, 167, 1989, 1443),
    ('160v', 10, 26, 167, 2029, 1446),
    ('160v', 14, 14, 167, 1420, 1860),
    ('160v', 14, 17, 167, 1654, 1837),
    ('160v', 14, 19, 167, 1748, 1841),
    ('160r', 16, 19, 166, 3408, 2538),
    ('160r', 16, 22, 166, 3602, 2527),
]


def strokes(im, x, y, level):
    ink = {(i, j) for i in range(x-15, x+16) for j in range(y-9, y+10)
           if im.getpixel((i, j)) < level}
    marks = []
    while ink:
        blob = [ink.pop()]
        for i, j in blob:
            for u in range(i-1, i+2):
                for v in range(j-1, j+2):
                    if (u, v) in ink:
                        ink.remove((u, v))
                        blob.append((u, v))
        if len(blob) >= 6:
            marks.append((sum(i for i,j in blob)/len(blob), len(blob)))
    return [n for _, n in sorted(marks)]


# Every D and 8, in order by line, on half-size view 166.
centres = [
    [(2702, 1088), (3570, 1021)],
    [(2405, 1204), (2846, 1174), (3503, 1117)],
    [(2870, 1269), (3557, 1205)],
    [(2309, 1420), (2598, 1385), (2883, 1360), (2936, 1355), (3217, 1323)],
    [(2808, 1460), (3623, 1404)],
    [(3529, 1510)],
    [(3002, 1674), (3522, 1625)],
    [(2454, 1822), (2519, 1816)],
    [(2331, 1946), (2614, 1916), (2893, 1887), (3340, 1851), (3728, 1810)],
    [(2397, 2030), (2942, 1985)],
    [(2522, 2127)],
    [(2384, 2248), (3051, 2190)],
    [(2316, 2363), (2692, 2333), (3427, 2279), (3611, 2258)],
    [(2840, 2426)],
    [(2555, 2534), (3170, 2500), (3513, 2471)],
    [(2760, 2627), (2984, 2606), (3424, 2581)],
    [(3415, 2684)],
    [(2462, 2836), (2887, 2814), (3118, 2801), (3260, 2793), (3612, 2770), (3674, 2777)],
]

def heads(folder, img):
    sheet = Image.new('L', (1152, 965), 255)
    draw = ImageDraw.Draw(sheet)
    with open('f160r/lines.tsv') as f:
        lines = list(csv.DictReader(f, delimiter='\t'))
    labels = []
    for i, (row, points) in enumerate(zip(lines, centres, strict=True), 1):
        positions = [(j, s) for j, s in enumerate(row['signs'].split(), 1) if s in ('8', 'D')]
        for (j, s), (x, y) in zip(positions, points, strict=True):
            a, b = (len(labels) % 8)*144, (len(labels) // 8)*155
            tile = img.crop((x-34, y-33, x+34, y+33))
            sheet.paste(tile.resize((136, 132)), (a, b))
            draw.text((a+10, b+133), f'{i}.{j}', fill=0)
            labels.append(s)
    assert labels.count('D') == 5 and labels.count('8') == 42
    draw.text((10, 937), 'Source gallica.bnf.fr / BnF, Français 15567, f. 160r', fill=0)
    sheet.save(folder / 'heads.png')


def main(folder):
    key = json.loads(Path('key_hand1_v3.json').read_text())
    pages = {n: Image.open(folder / f'{n}.jpg').convert('L') for n in range(164,168)}
    heads(folder, pages[166])
    out = Image.new('L', (710, 130*len(sites)+25), 255)
    draw = ImageDraw.Draw(out)
    for k, (folio, line, pos, view, x, y) in enumerate(sites):
        with open(f'f{folio}/lines.tsv') as f:
            rows = {int(r['line']): r['signs'].split() for r in csv.DictReader(f, delimiter='\t')}
        sign = rows[line][pos-1]
        tag = f'{folio}.{line}.{pos}'
        im = pages[view]
        print(tag, sign, key.get(sign), [strokes(im, x, y, level) for level in (50,80,110)])
        out.paste(im.crop((x-115, y-24, x+115, y+90)), (0, 130*k))
        out.paste(im.crop((x-27, y-12, x+27, y+12)).resize((270,120)), (270, 130*k))
        draw.text((565, 130*k+42), tag, fill=0)
    draw.text((10, 130*len(sites)), 'Source gallica.bnf.fr / BnF, Français 15567, ff. 158 and 160', fill=0)
    out.save(folder / 'combatte.png')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
