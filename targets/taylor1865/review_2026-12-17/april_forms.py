"""Selected ink checks. Label-aware manual placement. Coordinates are native pixels."""
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from PIL import Image
from phase import APRIL, APRIL_PT, MAURY, MAURY_PT, KEY, apply

BASE=Path(__file__).parent
# Frame, reference point near right end of baseline, earlier comparison sign or ?, location.
MARKS = [
    [44,2900,1520,"I","XISHGA"],
    [44,1834,1188,"I","JXHIFM"],
    [44,2882,1639,"I","NIOMR"],
    [44,2005,1650,"L","QLWM"],
    [44,1942,1772,"?","HBL"],
    [44,2568,2700,"L","TEL"],
    [44,1449,2842,"I","SI"],
    [44,3369,2810,"I","PMI"],
    [44,840,2970,"I","IVKQPH"],
    [44,1671,3188,"I","OCHI"],
    [44,2094,3183,"I","NILK"],
    [44,2167,3179,"L","NILK"],
    [44,1793,3295,"I","IY"],
    [45,906,2842,"L","LYWVEW"],
    [45,2443,2828,"I","EIEX"],
    [45,3170,2813,"L","LFGH"],
    [45,2086,2946,"I","THIB"],
    [45,2323,2936,"?","PORT"],
    [44,1940,1186,"F","JXHIFM"],
    [44,3056,1167,"?","UGFQ"],
    [45,3174,2701,"?","VFASGW"],
    [45,1294,2844,"?","LYWVFW"],
    [45,2344,2828,"E","EIEX1"],
    [45,2526,2827,"E","EIEX3"],
    [45,2969,2824,"F","MF"],
    [45,3273,2816,"F","LFGH"],
    [45,3319,2933,"E","EX"],
    [45,807,3073,"F","FVWJ"],
]


def count(im,x,y,dx,dy):
    part=np.array(im.crop((x-50,y-40,x+35,y+20)),float)
    dark=np.min(np.median(part,axis=(0,1))-part,axis=2)
    return int((dark[40+dy-15:40+dy-6,40+dx:60+dx]>20).sum())


def compare(pages):
    for i,(f,x,y,label,g) in enumerate(MARKS):
        scores=[count(pages[f],x,y,a,b) for a in range(-2,3) for b in range(-2,3)]
        print(i,f,x,y,g,label,scores[12],min(scores),max(scores))


def read(text,pt,jump=0,skip=False):
    print('Advance after first group',jump,'temporary advance at 23 and 24',skip)
    start=0
    raw=''
    for j,c in enumerate(text.split()):
        if j==1:
            start+=jump
        word=''.join(apply(letter,KEY,i+int(skip and i in (23,24))) for i,letter in enumerate(c,start))
        print(start,c,word)
        raw+=word
        start+=len(c)
    target=pt.replace(' ','')
    assert len(raw)==len(target)
    print('Matching selected letters',sum(a==b for a,b in zip(raw,target)),'of',len(raw),
          'differences by written index',[(i,a,b) for i,(a,b) in enumerate(zip(raw,target)) if a!=b])


if __name__=='__main__':
    table=(BASE/'frames.tsv').read_text().splitlines()
    pages={}
    for i,p in enumerate(sys.argv[1:],44):
        path=Path(p)
        assert any(row.startswith('11\t%04d\t%s\t'%(i,sha256(path.read_bytes()).hexdigest()))
                   for row in table if row.startswith('11\t%04d\t'%i))
        pages[i]=Image.open(path)
    compare(pages)
    a=APRIL.replace('HBLM','HBIM')
    m=MAURY.replace('VEAS','VFAS').replace('VEW','VFW').replace('JLG','JIG').replace('JMNH','JMMH')
    read(a,APRIL_PT)
    read(a,APRIL_PT,3)
    read(a,APRIL_PT,3,True)
    read(m,MAURY_PT)
