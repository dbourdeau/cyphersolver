"""Collation of 1418,15 with the frozen copies of 1418,14 (PROTOCOL.md). Tokens aligned on their value under K1 (or on the token when it has none)."""
import sys,difflib,random; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
def st_(fs):
    o=[]
    for f in fs:
        for a,ts in rows(H/f):
            o.append([(f[-7:-4]+a,t,dec(t,K1) or '['+t+']') for t in ts if t and t!='/.'])
    return o
A=st_(['copies/no14/C02.txt','copies/no14/C03.txt']); B=st_(['copies/final/D02.txt','copies/final/D03.txt'])
fl=lambda x:[t for l in x for t in l]
def match(a,b,i): return sum(m[2] for m in difflib.SequenceMatcher(None,[t[i] for t in a],[t[i] for t in b],False).get_matching_blocks())
if __name__=='__main__':
    a,b=fl(A),fl(B); n=len(b); out=[]
    out.append(f'tokens: no. 14 {len(a)}, no. 15 {n}')
    out.append(f'no. 15 tokens aligned with an identical token of no. 14: {match(a,b,1)} ({int(1000*match(a,b,1)/n)/10} %); with the same value: {match(a,b,2)} ({int(1000*match(a,b,2)/n)/10} %)')
    rng=random.Random(20261226); c=[]
    for _ in range(200):
        s=B[:]; rng.shuffle(s); c.append(match(a,fl(s),2))
    out.append(f'chance check, lines of no. 15 shuffled 200 times: best {max(c)} ({int(1000*max(c)/n)/10} %), mean {int(10*sum(c)/200)/10}')
    out.append('\nPlaces that differ, with one matching neighbour on each side (14 || 15):')
    ops=difflib.SequenceMatcher(None,[t[2] for t in a],[t[2] for t in b],False).get_opcodes()
    f=lambda x:' '.join(f'{t[1]}<{t[2]}>' if not t[2].startswith('[') else t[1]+'<->' for t in x) or '(nothing)'
    for op,i,j,k,l in ops:
        if op=='equal': continue
        at=(b[k] if k<n else b[-1])[0]
        out.append(f"{at}\t{f(a[max(0,i-1):i])} | {f(a[i:j])} | {f(a[j:j+1])}   ||   {f(b[max(0,k-1):k])} | {f(b[k:l])} | {f(b[l:l+1])}")
    out.append('\nSame value, other sign (homophones):')
    h=Counter()
    for op,i,j,k,l in ops:
        if op=='equal':
            for x,y in zip(a[i:j],b[k:l]):
                if x[1]!=y[1]: h[f'{x[1]} / {y[1]} = {x[2]}']+=1
    out+= [f'{v} x {q}' for q,v in h.most_common()]
    p=H/'COLLATION.txt'; assert not p.exists(); p.write_text('\n'.join(out)+'\n',encoding='utf-8'); print('\n'.join(out))
