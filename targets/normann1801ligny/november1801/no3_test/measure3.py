"""Does the key, unchanged, give the clear of the time? No cutting by hand and no run left out.
usage: python3 measure3.py key.tsv cipher.txt clear.txt [controls]
The decoded text is placed in order along the whole clear: the clear may be skipped freely between two runs (a run = consecutive numbers, or one word code),
inside a run match +1, mismatch -1, letter missing or added -1. Rate = letters agreeing / letters given by the key.
A: numbers only, control = letter values shuffled. B: word codes added, rate on the letters of the words, control = word values shuffled."""
import sys,re,random,unicodedata
from multiprocessing import Pool
def nm(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower().replace('ß','ss'))).replace('j','i').replace('y','i')
def clear(p):
    t=''
    for l in open(p,encoding='utf8'):
        if l[0]=='#' or '\t' not in l: continue
        l=l.split('\t',1)[1]
        l=re.sub(r'([mn])\u0304',r'\1\1',unicodedata.normalize('NFD',l)); l=re.sub(r'\{ajout: *([^}]*)\}',r'\1',l)
        t+=nm(re.sub(r'\[\?\]|\{[^}]*\}|\[[^\]]*\]','',l))
    return t
def tokens(p):
    out=[];o=False
    for l in open(p,encoding='utf8'):
        if l[0]=='#' or not l.strip(): out.append('|'); continue
        l=re.sub(r'\{[^}]*\}',' | ',l.replace('[?]','')); l=re.sub(r'\[[^\]]*\]',' | ',l)
        for x in re.split(r'[\s;/:,]+',l):
            y=x.strip('.').lower()
            if y=='iii': y='111'
            if y: out.append(y)
    return out
def decoded(T,k,words):
    """letters, free-gap flag before each letter, word flag"""
    D=[];br=True
    for y in T:
        if y.isdigit():
            v=k.get(y)
            if v is None: br=True      # number without a value: length unknown, the run ends
            elif v: D.append((v,br,0)); br=False
        else:
            br=True
            v=k.get(y) or k.get(y.replace('ij','y'))
            if words and v:
                for i,c in enumerate(nm(v)): D.append((c,i==0,1))
    return D
B=10000
def place(a):
    D,C,words=a; n=len(C); H=[0]*(n+1)
    for c,fr,w in D:
        if fr:
            m=-10**12
            for j in range(n+1):
                if H[j]>m: m=H[j]
                H[j]=m
        g=B+(1 if w==words else 0); N=[H[0]-B]; q=N[0]
        for j in range(n):
            x=H[j]+(g if C[j]==c else -B); y=H[j+1]-B; z=q-B
            q=x if x>=y and x>=z else y if y>=z else z
            N.append(q)
        H=N
    m=max(H); return m%B, m//B
if __name__=='__main__':
    k={};kind={}
    for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]:
        c,kd,v=l.split('\t')[:3]; k[c]=v; kind[c]=kd
    T=tokens(sys.argv[2]); C=clear(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 1000
    num=[y for y in T if y.isdigit()]; cod=[y for y in T if y!='|' and not y.isdigit()]
    print(f'clear {len(C)} letters; numbers {len(num)}, with a value {sum(y in k for y in num)}; codes {len(cod)}, with a value {sum(y in k or y.replace("ij","y") in k for y in cod)}')
    with Pool() as P:
        for name,w in (('A. numbers',0),('B. words',1)):
            D=decoded(T,k,w); tot=sum(d[2]==w for d in D); g,sc=place((D,C,w))
            pool=sorted(c for c in k if (c.isdigit() if not w else not c.isdigit()) and k[c]); rng=random.Random(1801); J=[]
            for _ in range(n):
                v=[k[c] for c in pool]; rng.shuffle(v); q=dict(k); q.update(zip(pool,v)); J.append((decoded(T,q,w),C,w))
            r=[a/max(1,sum(d[2]==w for d in j[0])) for (a,_),j in zip(P.map(place,J,8),J)]
            print(f'{name}: {g} of {tot} letters agree = {g/tot:.3f}; {n} controls: mean {sum(r)/n:.3f}, best {max(r):.3f}; score {sc}')
