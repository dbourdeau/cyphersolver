"""seg.py page run: decode aligned to the reading, word by word"""
import sys; from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import make_fills as M
C=M.C
def seg(p,r):
    t=M.toks(p,r); d=C.decode(t,M.pl,M.st); dec=[];src=[]
    for i,(v,gi,_) in enumerate(d):
        for s in C.syms(v): dec.append(s);src.append(i)
    W=C.parse_reading(M.RD[p,r]); rs=[];w=[]
    for k,(kd,ss,raw) in enumerate(W): rs+=ss;w+=[k]*len(ss)
    cur=0;out={}
    for a,b in C.align(dec,rs):
        if b is not None: cur=w[b]
        if a is not None: out.setdefault(cur,[]).append((src[a],dec[a]))
    for k,(kd,ss,raw) in enumerate(W):
        seen=[];s=''
        for i,x in out.get(k,[]):
            if i not in seen: seen.append(i); s+=f' {t[d[i][1]]}={d[i][0]}'
        print(f'{k:3} {raw:28}{s}')
for a in sys.argv[1:]:
    p,r=a.split(':'); print('==',a); seg(p,r)
