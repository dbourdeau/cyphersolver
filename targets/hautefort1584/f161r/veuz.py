"""Compare the letter after veu with every b and steep hook on 161r."""
import csv
import json
from pathlib import Path
from statistics import median
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

BASE = Path(__file__).resolve().parents[1]
folder = Path(sys.argv[1])
page = Image.open(folder / '167.jpg').convert('L')
assert page.size == (4395, 3440)
rows = {}
for name in ('f161r', 'f161r-end'):
    with (BASE / name / 'lines.tsv').open() as src:
        rows.update({int(r['line']): r['signs'].split()
                     for r in csv.DictReader(src, delimiter='\t')})

sites = {(3,17):(3530,602), (7,1):(2560,975), (9,22):(3716,1154),
         (16,9):(3096,1711), (22,5):(2794,2372), (22,21):(3800,2349),
         (23,1):(2548,2461), (24,4):(2730,2549), (24,28):(3875,2535),
         (26,12):(3102,2724)}
assert set(sites) == {(n,i) for n,row in rows.items()
                      for i,s in enumerate(row,1) if s=='b'}
with (BASE / 'hooks.tsv').open() as src:
    for r in csv.DictReader(src,delimiter='\t'):
        if r['folio'].startswith('f161r') and r['form']=='steep':
            n,i = int(r['line']),int(r['position'])
            assert rows[n][i-1]=='v'
            sites[n,i] = int(r['x']),int(r['y'])

key = json.loads((BASE / 'key_hand1_v3.json').read_text())
prefix = ''.join(key[s] for s in rows[3][:11])
assert prefix == 'lesauonsueu' and rows[3][11:13] == ['/','v']
print(prefix+key['b'], prefix+'z')


def shift(tile, level):
    mask = (np.asarray(tile)<level).astype('uint8')
    n,labels,stats,centers = cv2.connectedComponentsWithStats(mask)
    j = min((k for k in range(1,n) if stats[k,4]>50),
            key=lambda k:sum((centers[k]-33)**2))
    def edge(start):
        xs = [int(np.flatnonzero(line)[0]) for line in (labels==j)[start:start+9]
              if line.any()]
        return median(xs) if xs else None
    top,bottom = edge(18),edge(36)
    if top is not None and bottom is not None:
        return bottom-top


sheet = Image.new('L',(700,450),255)
for idx,((n,i),(x,y)) in enumerate(sites.items()):
    tile = page.crop((x-33,y-33,x+33,y+33))
    u,v = idx%5*140,idx//5*150
    sheet.paste(tile.resize((132,132)),(u,v))
    label = f'{n}.{i} {rows[n][i-1]}'
    ImageDraw.Draw(sheet).text((u+35,v+133),label,fill=0)
    print(label, *(shift(tile,t) for t in (165,180,185,190,195,200)))
sheet.save(folder/'veuz.png')
