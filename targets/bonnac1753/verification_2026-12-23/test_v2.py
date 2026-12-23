#!/usr/bin/env python3
# usage: test_v2.py key.tsv transcription.txt clear.txt [other_clear.txt ...]
# Same measure as mesure_bonnac.py (frozen in December); only the reading of key.tsv (status "sure") and of inline clear words differs.
import sys,re,random,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('j','i').replace('v','u')
def groups(p):
    g=[]
    for l in open(p,encoding='utf-8'):
        if not l.strip() or l.startswith(('#','==')): continue
        l=re.sub(r'«[^»]*»',' ',l); l=re.sub(r'~\S+~',' ',l)
        for t in l.split(): g.append(t if re.fullmatch(r'\d+',t) else None)
    return g
def table(p):
    T={}
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        q=l.rstrip('\n').split('\t')
        if q[0]=='code' or len(q)<3 or q[2].strip()!='sure': continue
        v=norm(q[1])
        if v: T[q[0].strip()]=v
    return T
def lcs(a,b):
    n=len(a); mask=(1<<n)-1; pos={}
    for i,c in enumerate(a): pos[c]=pos.get(c,0)|(1<<i)
    v=mask
    for c in b:
        u=v&pos.get(c,0); v=((v+u)|(v-u))&mask
    return n-bin(v).count('1')
clear=lambda p: norm(re.sub(r'\[[^\]]*\]',' ',' '.join(l for l in open(p,encoding='utf-8') if not l.startswith('#'))))
T=table(sys.argv[1]); G=groups(sys.argv[2]); C=clear(sys.argv[3])
def score(T,C=C):
    D=''.join(T.get(g,'') for g in G if g); return lcs(D,C)/len(D) if D else 0,len(D)
s,nD=score(T); cov=sum(1 for g in G if g in T)/len(G)
r=random.Random(1753); K=list(T); V=[T[k] for k in K]; ctl=[]
for _ in range(1000):
    v=V[:]; r.shuffle(v); ctl.append(score(dict(zip(K,v)))[0])
ctl.sort(); q=ctl[989]
ok='PASS' if cov>=.60 and s>=.88 and s-q>=.08 else ('FAIL' if s-q<.03 else 'UNDECIDED')
print(f'groups={len(G)} coverage={cov:.4f} letters_D={nD} letters_C={len(C)} score={s:.4f} ctl_q99={q:.4f} ctl_mean={sum(ctl)/1000:.4f} ctl_max={ctl[-1]:.4f} gap={s-q:+.4f} -> {ok}')
for o in sys.argv[4:]: print(f'  same decode against another letter {o.split("/")[-1]}: {score(T,clear(o))[0]:.4f} (letters {len(clear(o))})')
