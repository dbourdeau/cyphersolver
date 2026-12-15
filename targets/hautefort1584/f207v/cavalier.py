"""Compare 207v.19 ink and the two readings of et uolont(e) in the same hand."""
import csv
import gzip
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1]
key = json.loads((BASE / 'key_hand2.json').read_text())
pages = {}
for path in sorted(BASE.glob('f2*/lines.tsv')):
    with path.open() as src:
        pages[path.parent.name] = {int(r['line']): r['signs'].split()
                                   for r in csv.DictReader(src, delimiter='\t')}


def decode(seq):
    return ''.join(key.get(s,'?') if len(key.get(s,'?')) == 1 else '?' for s in seq)


def words():
    line = pages['f207v'][19]
    assert line[17:21] == ['divider', 'Q', 'DEL', 'q']
    print('keep', decode(line[9:17]+line[18:]))
    print('omit struck', decode(line[9:17]+line[18:19]+line[20:]))
    for p, rows in pages.items():
        for n, seq in rows.items():
            for i in range(len(seq)-1):
                if seq[i:i+2] == ['Q','q']:
                    print(p,n,i+1,decode(seq[max(0,i-3):i+5]))
    a = pages['f208r'][18][6:15]
    b = pages['f209r'][16][22:]+pages['f209r'][17][:2]
    print(a,decode(a),b,decode(b))
    assert decode(a)=='etuolonte' and decode(b)=='etuolote'
    raw = decode(b)[2:]
    with gzip.open(BASE.parents[1]/'lang/lexicons/fr.json.gz') as f:
        lex = json.load(f)
    print(raw, lex.get(raw,0))
    for w,n in lex.items():
        if len(w)==len(raw)+1 and any(w[:j]+w[j+1:]==raw for j in range(len(w))):
            print(w,n)


def sheet(folder):
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw
    page = Image.open(folder/'216.jpg').convert('L')
    assert page.size == (4821,3401)
    coords = [(1002,2452),(1284,2457),(1553,2456),(1765,2457),
              (782,2525),(1021,2534),(1452,2538),(1498,2538),(1540,2541),(1946,2536),
              (1266,2607),(1435,2621),(1599,2631)]
    sites = [(n,i,s) for n in (18,19,20)
             for i,s in enumerate(pages['f207v'][n],1) if s in ('Q','q','DEL')]
    out = Image.new('L',(600,450),255)
    draw = ImageDraw.Draw(out)
    for j,((x,y),site) in enumerate(zip(coords,sites,strict=True)):
        tile = page.crop((x-25,y-27,x+25,y+48))
        u,v = j%5*120,j//5*150
        out.paste(tile.resize((84,126)),(u+10,v))
        draw.text((u+18,v+126),f'{site[0]}.{site[1]} {site[2]}',fill=0)
        for cutoff in (120,150,180):
            mask = (np.asarray(tile)<cutoff).astype('uint8')
            width = mask[33:60,5:45].sum(axis=1).max()
            radius = cv2.distanceTransform(mask, cv2.DIST_L2, 5).max()
            print(*site, cutoff, width, round(float(radius),2))
    out.save(folder/'cavalier.png')


if __name__ == '__main__':
    words()
    if len(sys.argv)>1:
        sheet(Path(sys.argv[1]))
