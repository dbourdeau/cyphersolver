"""Decoder and letter model for 1418,9 / 10 / 14. Key tables and decode_token come unchanged from targets/sfondrati1583/decrypt.py."""
import re,sys,math,random,unicodedata,importlib.util,pathlib,statistics as st
from collections import Counter
H=pathlib.Path(__file__).resolve().parent.parent
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('v','u').replace('j','i').replace('y','i')
def model():
    global T,N,LT
    T=norm((H/'depot/quijote.txt').read_text(encoding='utf-8',errors='replace'))
    N=[Counter(T[i:i+n] for i in range(len(T)-n+1)) for n in (1,2,3,4)]; LT=len(T)
def p(ctx,c):
    r=(N[0][c]+.5)/(LT+13)
    for n in (1,2,3):
        if len(ctx)>=n:
            d=N[n-1][ctx[-n:]]; r=(N[n][ctx[-n:]+c]+5*r)/(d+5)
    return r
def score(segs):
    t=0;n=0
    for s in segs:
        s=norm(s)
        for i,c in enumerate(s): t+=math.log(p(s[max(0,i-3):i],c)); n+=1
    return t/max(n,1),n
sp=importlib.util.spec_from_file_location('dec',H/'depot/decrypt.py'); D=importlib.util.module_from_spec(sp); sp.loader.exec_module(D)
tb=D.load_key_tables(H/'depot/key.tsv')
for a,b in zip(tb,D.load_key_tables(H/'depot/key_addendum_2026-12-01.tsv')): a.update(b)
K0=dict(m=tb[0],s=tb[1],c=tb[2],x=tb[3],n=tb[4],l={})
NEXT=dict(o='n',m='l',v='t',d='c',e='d',r='qu',y='x',a='z',c='b',g='f',h='g',i='h',l='i',n='m',q='p',s='r',t='s',J='c')
NEXTV=dict(b='a',f='e',p='o',x='u',z='y')
K1=dict(K0,l=dict(NEXT))
GR={'4|':'41','4@':'46','5@':'56','D|':'Di'}   # spellings of the published key for the same shapes (SIGN_CONVENTIONS.md)
ORD="*:',^;=~"
CODES=('le','he','xe')   # letter groups ending in e that are kept as code words
TOK=re.compile(r"^(\d+|[A-Za-zΔ{ℓ]+?)([+.@e|]{0,2})([*:'^,;=~]*)$")
def tokens(line):
    """clean one copied line -> list of tokens; clear text removed (None = break); struck signs dropped"""
    o=[]
    for part in re.split(r'(<[^>]*>)',line):
        if part.startswith('<'): o.append(None); continue
        for t in part.split():
            t=t.replace('?','')
            if t=='' or '[' in t: o.append(None if t=='' else '[..]'); continue
            if t=='/': continue
            if '°' in t: continue
            o.append(canon(t))
    return o
def canon(t):
    m=re.match(r"^(\d+|[A-Za-zΔ{ℓ]+?)([*:'^,;=~]*)([+.@e|]{0,2})([*:'^,;=~]*)$",t)
    if not m: return t
    b,a,v,c=m.groups()
    s=a+c; s=''.join(sorted(set(s),key=ORD.index))
    return b+v+s
def dec(t,K):
    """value of a token, or None"""
    if t is None or t=='[..]' or '=' in t or '~' in t: return None
    m=TOK.match(t)
    if not m: return None
    b,v,s=m.groups()
    if v=='e' and b+v in CODES: b,v=b+v,''
    ext=bool(K['l'])
    und=';' in s; s=s.replace(';',''); 
    if und:
        for c in (b+v+'.'+s,b+v+'_m'+s):
            if c in K['x']: return K['x'][c]
        if not ext: return None
    core=GR.get(b+v,b+v); t2=core+s
    ok,x=D.decode_token(t2,K['m'],K['s'],K['c'],K['x'],K['n'])
    if ok: r=x.replace('*','')
    else:
        r=None
        if ext:
            coda=''.join(K['s'].get(c,'') for c in s if c!='*'); st_='*' in s
            C=K['l'].get(b) or (K['c'].get(b) if len(v)!=1 else None) or ('y' if b=='{' else None)
            if v=='' and b in NEXTV: C=NEXTV[b]
            if C and (len(b)==1 or b.isdigit()):
                syl=C+''.join(K['m'][c] for c in v)
                if st_ and syl[0] in 'lrsfn': syl=syl[0]+syl
                r=syl+coda
    if r is not None and und: r+='m'
    return r
def rows(f):
    o=[]
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if '\t' not in l: continue
        a,b=l.split('\t',1); o.append((a,tokens(b)))
    return o
def segs(R,K):
    o=[];cur=''
    for a,ts in R:
        for t in ts:
            x=dec(t,K)
            if x is None:
                if cur: o.append(cur)
                cur=''
            else: cur+=x
    return o+([cur] if cur else [])
def cover(R,K):
    s=[t for _,ts in R for t in ts if t is not None]; return len(s),sum(dec(t,K) is not None for t in s)
def perm(d,rng):
    ks=list(d); vs=[d[k] for k in ks]; w=vs[:]
    while w==vs or sum(a==b for a,b in zip(w,vs))>1: rng.shuffle(w)
    return dict(zip(ks,w))
def vperm(rng):
    L='aeiou'; w=list(L)
    while ''.join(w)==L: rng.shuffle(w)
    return dict(zip(L,w))
def ctrl(K,kind,rng):
    K=dict(K)
    if kind=='C':
        K['c']=perm(K['c'],rng)
        if K['l']: K['l']=perm(K['l'],rng)
    elif kind=='L': K['l']=perm(K['l'],rng)
    else:
        q=vperm(rng); K['m']={k:q.get(v,v) for k,v in K['m'].items()}
        q2=vperm(rng); K['x']={k:(q2[v] if v in q2 else v) for k,v in K['x'].items()}
    return K
def stat(R,K,kinds,n,seed=20261225):
    s,l=score(segs(R,K)); rng=random.Random(seed); d={}
    for kd in kinds:
        c=[score(segs(R,ctrl(K,kd,rng)))[0] for _ in range(n)]
        d[kd]=dict(max=max(c),mean=st.mean(c),z=(s-st.mean(c))/st.stdev(c) if st.stdev(c)>1e-9 else 0.0,gap=s-max(c),above=sum(x>=s for x in c))
    return s,l,d
def show(R,K):
    for a,ts in R:
        print(a,' '.join('/' if t is None else (dec(t,K) or f'[{t}]') for t in ts))
