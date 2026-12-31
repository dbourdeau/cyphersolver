"""Calibration of the agreement measure on OTHER letters only (never the target)."""
import sys,random; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
def raw(p,sep):
    o=[]
    for i,l in enumerate(open(p,encoding='utf-8')):
        if l.startswith('#') or not l.strip(): continue
        if sep=='bar':
            if '|' not in l or re.search(r'[a-z]{5,} ',l): continue
            l=l.rsplit('|',1)[0]; l=re.sub(r'<[^>]*>','',l); l=re.sub(r'(\d)ʹ(\d)',r'\1\2ʹ',l).replace('ʹ',"'").replace('̄','~').replace('̀','').replace('̃','').replace('̈','').replace('[','').replace(']','')
            o.append((str(i),[t for t in l.split() if t not in '(/']))
        else: o.append((str(i),[t.replace('L','!').replace('R','%') if re.match(r'^\d',t) else t for t in re.sub(r'<[^>]*>','',l.split(':',1)[1]).split()]))
    return o
A=[('cg13',raw(H/'calib/f10.txt','bar')+raw(H/'calib/f12.txt','bar'),('mendoza1589',)),('cg12',[(a,[None if t is None else t.replace(':','!') for t in ts]) for a,ts in rows(H/'calib/cg12_171a.txt')+rows(H/'calib/cg12_171b.txt')],()),('cp30',[(a,[t if t is None else re.sub(r'(?<=[\d.+@e|])v',"%",t) for t in ts]) for a,ts in rows(H/'calib/cp30_004.txt')],()),('binasco1592',raw(H/'calib/bin43.txt','x'),('binasco',))]
for nm,R,skip in A:
    L=Lex(skip); 
    print('==',nm)
    if '-v' in sys.argv: show(R[:6],*KEYS[nm]())
    for k,mk in KEYS.items():
        T,f=mk(); a,v,n=agreement(R,T,f,L); rng=random.Random(1); c=[agreement(R,shuffled(T,rng),f,L)[0] for _ in range(40 if k!=nm else 200)]
        print(f'  key {k:12s} agreement {a:.3f} valued {v:.3f} signs {n}  shuffled max {max(c):.3f} mean {sum(c)/len(c):.3f}')
