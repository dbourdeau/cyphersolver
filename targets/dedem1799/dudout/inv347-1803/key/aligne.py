#!/usr/bin/env python3
# usage: aligne.py TABLE.tsv CHIFFRE.txt CLAIR.txt  -> alignement groupe par groupe (apprentissage seulement)
# DP : groupe connu = valeur vs C[j:j+k] (coût = distance d'édition) ou « révisé » (coût 2,2+0,2k) ; inconnu = k lettres (coût 0,6+0,2k) ;
#      nul = 0 lettre (coût 1,2) ; début et fin du clair libres. Sortie relue à la main (ALIGN-*.tsv annotés).
import sys, re, unicodedata
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if 'a' <= c <= 'z')
    return s.replace('j','i').replace('v','u').replace('y','i')
def groups(path):
    g=[]
    for l in open(path,encoding='utf-8'):
        if not l.strip() or l.startswith('#'): continue
        l=l.split('#')[0]
        for t in l.split():
            if re.fullmatch(r'L\d+',t): continue
            t=re.sub(r'\[.*?\]','',t).rstrip('?').replace('+','x')
            if re.match(r'\d',t): g.append(t)
    return g
def table(path):
    T={}
    for l in open(path,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p=l.rstrip('\n').split('\t')
        if p[0]=='code' or len(p)<2: continue
        v=norm(p[1])
        if v: T[p[0].strip()]=v
    return T
def ed(a,b):
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur=[i]
        for j,y in enumerate(b,1): cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(x!=y)))
        prev=cur
    return prev[-1]
T=table(sys.argv[1]); G=groups(sys.argv[2])
C=norm(' '.join(l for l in open(sys.argv[3],encoding='utf-8') if not l.startswith('#')))
n,m=len(G),len(C); INF=1e9
D=[[INF]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]
for j in range(m+1): D[0][j]=0.3*j  # début du clair pénalisé
for i in range(1,n+1):
    g=G[i-1]; v=T.get(g)
    for j in range(m+1):
        best=D[i-1][j]+1.2; bk=(j,'nul')
        for k in range(1,15):
            if k>j: break
            p=D[i-1][j-k]
            if p>=INF: continue
            if v:
                c=ed(v,C[j-k:j]) if abs(k-len(v))<=2 else INF
                if p+c<best: best=p+c; bk=(j-k,'ok' if c==0 else 'var%d'%c)
                if p+2.2+0.2*k<best: best=p+2.2+0.2*k; bk=(j-k,'REV')
            else:
                if p+0.6+0.2*k<best: best=p+0.6+0.2*k; bk=(j-k,'new')
        D[i][j]=best; B[i][j]=bk
jbest=min(range(m+1),key=lambda j:D[n][j]); j=jbest; out=[]
for i in range(n,0,-1):
    pj,kind=B[i][j]; out.append((G[i-1],T.get(G[i-1],''),C[pj:j],kind)); j=pj
out.reverse()
print(f"# cout={D[n][jbest]:.1f} clair_utilise={out[0] and 0}..{jbest}/{m}")
for g,v,s,k in out: print(f"{g}\t{v}\t{s}\t{k}")
