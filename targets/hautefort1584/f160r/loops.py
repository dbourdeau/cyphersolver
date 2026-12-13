"""Compare the lower and upper returns of S and D on BnF fr. 15567 f. 160r."""
import csv
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

# Hand-picked centres on the half-size page, keyed by line and sign.
centres = {
    (1, 13): (3121, 1063),
    (1, 27): (3754, 1005),
    (2, 4): (2451, 1203),
    (2, 15): (3035, 1156),
    (2, 26): (3553, 1117),
    (3, 12): (2825, 1273),
    (3, 14): (2931, 1264),
    (3, 18): (3118, 1241),
    (4, 12): (2883, 1360),
    (5, 15): (3142, 1445),
    (5, 21): (3508, 1414),
    (5, 24): (3671, 1402),
    (6, 22): (3607, 1503),
    (7, 9): (2826, 1691),
    (8, 1): (2328, 1832),
    (8, 3): (2454, 1823),
    (8, 5): (2582, 1806),
    (8, 14): (3124, 1770),
    (9, 1): (2331, 1946),
    (10, 15): (3224, 1970),
    (11, 22): (3644, 2038),
    (12, 3): (2472, 2241),
    (12, 6): (2650, 2228),
    (12, 20): (3524, 2155),
    (13, 2): (2401, 2356),
    (14, 1): (2338, 2464),
    (14, 8): (2774, 2428),
    (15, 7): (2674, 2538),
    (16, 7): (2760, 2627),
    (16, 20): (3494, 2576),
    (16, 23): (3658, 2556),
    (16, 25): (3779, 2549),
    (18, 1): (2339, 2842),
    (18, 23): (3674, 2777),
}
url = 'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f166/'


def fetch(root, name, region):
    path = root / name
    if not path.exists():
        subprocess.run(['curl', '-fsSL', url + region + '/0/default.jpg',
                        '-o', str(path)], check=True)
    with Image.open(path) as im:
        return im.convert('L')


def offset(tile, cutoff):
    scale = tile.width // 58
    pixels = cv2.GaussianBlur(np.asarray(tile), (4*scale+1,)*2, 0.75*scale)
    count, labels = cv2.connectedComponents((pixels < cutoff).astype('uint8'))
    pad = 8*scale
    area = np.bincount(labels[pad:-pad, pad:-pad].ravel(), minlength=count)
    if count < 2 or not area[1:].max():
        return None
    y, x = np.where(labels == 1 + area[1:].argmax())
    band = (int(y.max())-int(y.min())+1)*0.32
    top = x[y < y.min()+band].min()
    bottom = x[y > y.max()-band].min()
    return (int(bottom)-int(top))/scale


def main(root):
    root.mkdir(parents=True, exist_ok=True)
    page = fetch(root, '166.jpg', 'full/pct:50')
    assert page.size == (4395, 3444)
    with Path(__file__).with_name('lines.tsv').open() as source:
        labels = {(int(r['line']), j): s for r in csv.DictReader(source, delimiter='\t')
                  for j, s in enumerate(r['signs'].split(), 1) if s in ('S', 'D')}
    assert labels.keys() == centres.keys()
    sheet = Image.new('L', (700, 634), 255)
    draw = ImageDraw.Draw(sheet)
    cutoffs = (165, 180, 190, 195, 200, 205)
    print('site label scale', *cutoffs)
    for i, (site, (x, y)) in enumerate(centres.items()):
        name = '%d.%d' % site
        tile = page.crop((x-29, y-29, x+29, y+29))
        a, b = (i % 7)*100, (i // 7)*122
        sheet.paste(tile.resize((96, 96)), (a, b))
        draw.text((a+6, b+99), name+' '+labels[site], fill=0)
        print(name, labels[site], 1, *(offset(tile, k) for k in cutoffs))
        if labels[site] == 'D' or site == (11, 22):
            region = f'{2*x-58},{2*y-58},116,116/116,'
            detail = fetch(root, 'loop-'+name+'.jpg', region)
            assert detail.size == (116, 116)
            print(name, labels[site], 2, *(offset(detail, k) for k in cutoffs))
    draw.text((6, 612), 'Source gallica.bnf.fr / BnF   ·   Français 15567   ·   f. 160r', fill=0)
    sheet.save(root / 'loops-160r.png')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
