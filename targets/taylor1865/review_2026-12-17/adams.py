"""9 March E/F and I/L measurements and internal checks on both Adams messages."""
from hashlib import sha256
from pathlib import Path
import sys
from PIL import Image
from selected import cases
from april_forms import count
from lee import KEY,apply
from audit import COMPLETE

# No adjustment to the measured points after checking the resulting counts.
# One-based group and sign (after the faint R is set aside), reference x,y.
SITES=[
    [1,4,5449,975],
    [2,1,5638,978],
    [2,3,5793,977],
    [3,1,6322,976],
    [5,3,5752,1115],
    [7,1,6279,1122],
    [8,3,7191,1122],
    [9,2,4548,1249],
    [9,4,4737,1248],
    [9,5,4819,1242],
    [10,4,5455,1251],
    [12,1,4469,1385],
    [12,2,4576,1382],
    [12,4,4757,1381],
    [12,5,4849,1379],
    [15,3,7032,1661],
    [16,1,4448,1781],
    [16,3,4619,1790],
    [16,4,4707,1787],
    [17,7,5515,1791],
    [18,2,4908,2061],
    [19,1,5250,2068],
    [20,2,5744,2070],
    [24,2,5875,2205],
    [24,3,5976,2206],
    [25,2,6829,2205],
    [26,4,7289,2209],
    [28,1,5029,2339],
    [29,2,5693,2344],
]


def main(path):
    assert sha256(path.read_bytes()).hexdigest()=='b0e66c83d35474766226bc2bd2b3715b7a73b29eb20acb6b9a8a2aaa9d72d550'
    im=Image.open(path)
    for name,groups,words in list(cases())[:2]:
        key=COMPLETE if name=='T01' else KEY
        groups=[g.replace('?','').replace('*R','').replace('*K','') for g in groups]
        raw=''.join(groups)
        pt=''.join(w.strip('[?]') for w in words)
        assert len(pt)==len(raw)
        phases=[(i-2 if name=='T01' and 140<=i<150 else i)%15 for i in range(len(raw))]
        print(name)
        for i,(k,p,c) in enumerate(zip(phases,pt,raw)):
            need=apply(p,key,k,1)
            if need!=c:
                same=[(j,raw[j]) for j in range(len(raw)) if j!=i and
                      pt[j]==p and key[phases[j]]==key[k]]
                print(i,p,key[k],c,'need',need,'same plain and key',same)
    assert [(i,j) for i,g in enumerate(groups,1) for j,c in enumerate(g,1) if c in 'EFIL']==[
            (i,j) for i,j,_,_ in SITES]
    print('Group, sign, selected, x, y, count, min and max for 2px shifts')
    for i,j,x,y in SITES:
        c=groups[i-1][j-1]
        scores=[count(im,x,y,a,b) for a in range(-2,3) for b in range(-2,3)]
        print(i,j,c,x,y,scores[12],min(scores),max(scores))
    # All single omissions and all start phases against the proposed text.
    raw=''.join(list(cases())[1][1]).replace('?','').replace('*','')
    assert len(raw)==len(pt)+1
    trials=[]
    for start in range(15):
        ct=apply(pt,KEY,start,1)
        for j,c in enumerate(raw):
            d=sum(u!=v for u,v in zip(raw[:j]+raw[j+1:],ct))
            trials.append((d,start,j,c))
    print(len(trials),'trials. Errors, starting phase, omitted index, sign')
    print(sorted(trials)[:8])


if __name__=='__main__':
    main(Path(sys.argv[1]))
