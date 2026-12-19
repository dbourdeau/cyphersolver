"""Measure the direction of the hook after l against the two forms in hooks.py."""
from pathlib import Path
import sys

from code_context import KEYS, streams
from hooks import HOOKS

# Half-size centres on 215 and 216. The first four cover all v on 207r.
controls = {
    ('f207r','05',22): (3843,1378), ('f207r','12',1): (2974,1923),
    ('f207r','13',1): (2976,1991), ('f207r','20',12): (3504,2528),
    ('f208r','04',13): (2902,1354), ('f208r','06',15): (2874,1504),
    ('f208r','09',11): (2756,1732), ('f208r','12',25): (3402,1996),
}
targets = {('f207r','05',24): (3932,1373), ('f207r','24',28): (4163,2820),
           ('f208r','12',3): (2378,1946)}
rows = [(loc, s) for hand, loc, s in streams() if hand == 1]
signs = dict(rows)
assert {loc for loc, s in rows if s in ('bs', 'small-v')} == set(targets)
assert all(signs[k] == 'v' for k in controls)
assert all(k in controls for k, s in rows if s == 'v' and k[0] == 'f207r')
for i, (loc, s) in enumerate(rows):
    if loc in targets:
        assert rows[i-1][1] == 'W'
        print(loc, ''.join('z' if k == loc else KEYS[1].get(t, '?')
                          for k,t in rows[i-6:i+7]))


def compare(folder):
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw

    sites = [(r['form'], k, int(r['view']), int(r['x']), int(r['y']))
             for k,r in HOOKS.items()]
    for name, group in [('qui', controls), ('test', targets)]:
        for k, (x,y) in group.items():
            sites.append((name, k, 215 if k[0]=='f207r' else 216, x,y))
    pages = {v: np.asarray(Image.open(folder / f'{v}.jpg').convert('L'))
             for v in {s[2] for s in sites}}
    out = Image.new('RGB', (820, 112*6), 'white')
    draw = ImageDraw.Draw(out)
    for i,(name,(folio,line,pos),view,x,y) in enumerate(sites):
        a = pages[view][y-40:y+40, x-40:x+40]
        scores = []
        for cutoff in (175,185,195):
            n, labels, stats, centres = cv2.connectedComponentsWithStats((a<cutoff).astype('uint8'))
            keep = [j for j in range(1,n) if stats[j,4]>60]
            j = min(keep, key=lambda j: sum((centres[j]-40)**2))
            yy,xx = np.where(labels==j)
            scores.append(round(float(np.corrcoef(xx,yy)[0,1]), 2))
            if cutoff == 185:
                u,w = i%8*102, i//8*112
                tile = Image.fromarray(a).convert('RGB')
                tile.paste((180,20,20), mask=Image.fromarray(labels==j))
                out.paste(tile,(u+10,w))
                draw.text((u+3,w+81),f'{folio[1:]}.{line}.{pos}',fill=0)
                draw.text((u+3,w+94),f'{name} {scores[-1]}',fill=0)
        print(name, folio, line, pos, *scores)
    out.save(folder/'plurals.png')


if __name__ == '__main__' and len(sys.argv)==2:
    compare(Path(sys.argv[1]))
