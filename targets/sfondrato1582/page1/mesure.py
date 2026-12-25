"""Mesure unique (PROTOCOLE.md + AVENANT-1.md). python3 -I -B mesure.py corpus"""
import re,sys,json,math,random,unicodedata,importlib.util,pathlib,statistics as st
from collections import Counter
H=pathlib.Path(__file__).resolve().parent
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('v','u').replace('j','i').replace('y','i')
# modèle de lettres d'ordre 4, interpolé
T=norm(open(sys.argv[1],encoding='utf-8',errors='replace').read())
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
def rows(f,skip=1):
    o=[]
    for l in open(H/f,encoding='utf-8'):
        a,b=l.rstrip('\n').split('\t',1); b=re.sub(r'<[^>]*>','',b)
        o.append((a,[x.replace('?','') for x in b.split() if x!='?']))
    return o
# --- clé Gênes 1577
J=json.load(open(H/'depot/key_donjuan.json')); 
KG=dict(v=dict(J['vowels']),c=dict(J['cons']),m={**{k:x for k,x in J['marks'].items() if k!='6'},'@':'i','|':'u'},codes=J['codes'],words=J['words'],num=J['numcodes'],sup=J['sup'])
TOK=re.compile(r"^(\.?)(\d+)([+.@e|]*)([\^_v'`¨=†]*)$")
def dG(t,K):
    if t in('ijm¨','ym¨','ijm'): t='yim'
    if '†' in t: return None
    if t in K['words']: return None if len(t)>1 else K['words'][t]
    m=TOK.match(t)
    if not m: return None
    dot,num,mk,sup=m.groups()
    if num in K['num'] and not mk: return None
    if num in K['v'] and (mk in('','.')): b=K['v'][num]
    else:
        C=K['c'].get(num)
        if num=='2' and mk: C='f'
        if dot and num=='7': C='ch'
        if C is None: return None
        if '=' in sup: C=C.replace('r','l')
        if '¨' in sup: C=C+C
        b=C+''.join(K['m'][x] for x in mk)
    return b+''.join(K['sup'].get(s,'') for s in sup)
# --- clé Cg.12, décodeur du dépôt
sp=importlib.util.spec_from_file_location('dec',H/'depot/decrypt.py'); D=importlib.util.module_from_spec(sp); sp.loader.exec_module(D)
tb=D.load_key_tables(H/'depot/key.tsv')
for a,b in zip(tb,D.load_key_tables(H/'depot/key_addendum_2026-12-01.tsv')): a.update(b)
KC=dict(m=tb[0],s=tb[1],c=tb[2],x=tb[3],n=tb[4])
def norm220(ts):
    o=[]
    for t in ts:
        t=t.replace('Φ','D').replace('_','~').replace('†','*').strip()
        if t in('b','6') and o and t=='6' and re.fullmatch(r'\d+',o[-1]): o[-1]+='@'; continue
        t=re.sub(r'^(\d?)b(?=[+.@e|\d]|$)',r'\g<1>6',t)
        if t=='6' and o and o[-1]=='6': o[-1]='6@'; continue
        m=re.match(r"^(\d+|D)([\^',:*]+)([+.@e|])(.*)$",t)
        if m: t=m[1]+m[3]+m[2]+m[4]
        o.append(t)
    return o
def dC(t,K):
    ok,x=D.decode_token(t,K['m'],K['s'],K['c'],K['x'],K['n']); 
    return x.replace('*','') if ok else None
def segs(R,f,K):
    o=[];cur=''
    for a,ts in R:
        for t in ts:
            x=f(t,K)
            if x is None: 
                if cur: o.append(cur)
                cur=''
            else: cur+=x
    return o+([cur] if cur else [])
def perm(d,rng,keep=()):
    ks=list(d); vs=[d[k] for k in ks]; w=vs[:]
    while w==vs or sum(a==b for a,b in zip(w,vs))>1: rng.shuffle(w)
    return dict(zip(ks,w))
def vperm(rng):
    L='aeiou'; w=list(L)
    while ''.join(w)==L: rng.shuffle(w)
    return dict(zip(L,w))
def ctrl(K,kind,rng):
    K=dict(K)
    if kind=='C': K['c']=perm(K['c'],rng)
    else:
        q=vperm(rng); K['m']={k:q.get(v,v) for k,v in K['m'].items()}
        q2=vperm(rng); w='v' if 'v' in K else 'x'
        K[w]={k:(q2[v] if v in q2 else v) for k,v in K[w].items()}
    return K
out=[]
def run(nom,R,f,K,g,K2,seed):
    s,n=score(segs(R,f,K)); tot=sum(len(t) for _,t in R); lus=sum(f(t,K) is not None for _,ts in R for t in ts)
    rng=random.Random(seed); r=f"{nom}: signes {tot}, décodés {lus} ({lus/tot:.1%}), lettres {n}, score {s:.3f}"
    al=[]
    for kd in 'CV':
        c=[score(segs(R,f,ctrl(K,kd,rng)))[0] for _ in range(100)]; al+=c
        r+=f" | témoins {kd}: moy {st.mean(c):.3f} max {max(c):.3f} z {(s-st.mean(c))/st.stdev(c):.1f}"
    s2,n2=score(segs(R,g,K2)); r+=f" | clé croisée {s2:.3f} ({n2} l.) | {'PASS' if s>max(al) else 'ECHEC'} max"
    out.append(r)
B8=rows('copie-B/218-p1-bis.txt')[1:]; A8=rows('copie-A/218-p1.txt')[1:]
B0=[(a,norm220(t)) for a,t in rows('copie-B/220.txt')[1:]]; A0=[(a,norm220(t)) for a,t in rows('copie-A/220-p1.txt')[1:]]
run('218 B (principale)',B8,dG,KG,dC,KC,1582); run('220 B (principale)',B0,dC,KC,dG,KG,1582)
run('218 A (secondaire)',A8,dG,KG,dC,KC,1583); run('220 A (secondaire)',A0,dC,KC,dG,KG,1583)
r=random.Random(5); i=r.randrange(LT-20000); out.append(f"repère : espagnol du corpus {score([T[i:i+1500]])[0]:.3f}")
open(H/'MESURE.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
for nom,R,f,K in(('218-B',B8,dG,KG),('218-A',A8,dG,KG),('220-B',B0,dC,KC),('220-A',A0,dC,KC)):
    with open(H/f'decode-{nom}.txt','w') as o:
        for a,ts in R: o.write(a+'\t'+' '.join((f(t,K) or f'[{t}]') for t in ts)+'\n')
