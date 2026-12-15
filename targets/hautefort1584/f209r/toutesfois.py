"""Test 7o before es-fois and the stroke inside il on 209r.21."""
from collections import Counter
import csv
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent


def signs():
    found = []
    for path in sorted(HERE.parent.glob('f2*/lines.tsv')):
        with path.open() as src:
            for row in csv.DictReader(src, delimiter='\t'):
                n = int(row['line'])
                seq = row['signs'].split()
                for i, sign in enumerate(seq):
                    if sign == '7o':
                        print(path.parent.name, n, i+1, seq[i-3:i+5])
                    if path.parent == HERE and n >= 19 and sign in ('X', 'X-overwritten'):
                        found.append((n, i+1, sign))
                if path.parent == HERE and n == 21:
                    assert seq[15:] == '7o 8 S flourished-f H X-overwritten W L Q S q'.split()
    return found


def contexts(folder):
    paths = sorted(folder.glob('*henr_djvu.txt'))
    assert len(paths) == 5
    texts = [p.read_text().lower() for p in paths]
    sets = []
    for pattern in (r'\b(\w+)\W+son\W+part[iy]\b', r'\b(\w+)\W+au\W+long\b',
                    r'\ble\W+(\w+)\W+semble\b', r'\b(\w+)esfo[yi]s\b'):
        counts = Counter(w for text in texts for w in re.findall(pattern, text))
        print(pattern, counts['tout'], counts.most_common(5))
        sets.append(set(counts))
    print('shared by first two', sorted(sets[0] & sets[1]))
    print('also before esfois', sorted(sets[0] & sets[1] & sets[3]))
    for pattern in (r'\btoutesfois\W+il\b', r'\bil\W+n.est\W+pas\W+que\b'):
        print(pattern, sum(len(re.findall(pattern, t)) for t in texts))


def compare(folder, sites):
    from PIL import Image, ImageDraw
    import cv2
    import numpy as np
    points = [(3294,1899),(3570,1904),(3523,2068),(4033,2080),(3520,2223),
              (3968,2227),(3090,2309),(3332,2310),(3640,2384),(3978,2384)]
    page = Image.open(folder / '217.jpg').convert('L')
    assert page.size == (4822,3403)
    sheet = Image.new('L',(700,320),255)
    draw = ImageDraw.Draw(sheet)
    for i, (site, (x,y)) in enumerate(zip(sites, points, strict=True)):
        tile = page.crop((x-32,y-35,x+32,y+35))
        a,b = i%5*140, i//5*160
        sheet.paste(tile.resize((128,140)),(a,b))
        draw.text((a+25,b+142),f'{site[0]}.{site[1]}',fill=0)
        radii = []
        for t in (80,120,160,180):
            mask = (np.asarray(tile)<t).astype('uint8')
            radii.append(round(float(cv2.distanceTransform(mask,cv2.DIST_L2,5).max()),2))
        print(site, radii)
    sheet.save(folder/'toutesfois.png')


if __name__ == '__main__':
    sites = signs()
    contexts(Path(sys.argv[1]))
    compare(Path(sys.argv[2]), sites)
