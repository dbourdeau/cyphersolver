"""Mesure V3 Muñoz de Córdoba 1521 (avenant AV3-1012). Identique à measure.py/measure_v2.py SAUF :
 - lexique = lexique_base.txt + lexique_verbes.txt + lexique-v3/lexique_corpus_1500_1530.txt (corpus castillan 1496-1525 hors Osuna + abréviations) ;
 - COUPE=1 (variable d'env.) : le 1er segment d'une unité peut être une FIN (≥ 3 lettres) et le dernier un DÉBUT (≥ 3 lettres) d'un mot du lexique (mots coupés entre groupes).
Unité = groupe ≥ 3 signes ; S = part d'unités lisibles ; 200 témoins = permutations des valeurs (graine 20261210). Clé : KEYF (défaut KEY-V2-GELEE-1012.tsv)."""
import sys,re,random,unicodedata,os
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    w=w.replace('ç','c').replace('z','c').replace('v','u').replace('y','i').replace('j','x').replace('h','')
    return re.sub(r'(.)\1+',r'\1',w)
H=os.path.dirname(os.path.abspath(__file__)); L=set()
for f,pl in [('lexique_base.txt',1),('lexique_verbes.txt',0),('lexique-v3/lexique_corpus_1500_1530.txt',0)]:
    for w in open(os.path.join(H,f),encoding='utf-8').read().split():
        n=norm(w); L.add(n)
        if pl: L.add(norm(w+'s')); L.add(norm(w+'es'))
L.discard('')
COUPE=os.environ.get('COUPE','0')=='1'
PRE=set();SUF=set()
if COUPE:
    for w in L:
        for i in range(3,len(w)): PRE.add(w[:i]); SUF.add(w[-i:])
MAXW=max(map(len,L))
K={}
for l in open(os.path.join(H,os.environ.get('KEYF','KEY-V2-GELEE-1012.tsv')),encoding='utf-8'):
    if '\t' in l and not l.startswith('%'):
        k,v=l.rstrip('\n').split('\t'); K[k]=v.split('/')
def units(path):
    U=[]
    for line in open(path,encoding='utf-8'):
        if ' | ' not in line or line.startswith('#'): continue
        t=re.sub(r'\[clair[^\]]*\]',' / ',line.split(' | ',1)[1]); t=re.sub(r'\(bloc[^)]*\)','',t)
        for g in t.split('/'):
            toks=[x for x in re.findall(r'X\([^)]*\)|\S+',g) if x!='.']
            toks=[[('X'+a[2:-1].split(':')[0].strip()) if a.startswith('X(') else a for a in x.split('|')] if not x.startswith('X(') else ['X'+x[2:-1].split(':')[0].strip()] for x in toks]
            if len(toks)>=3: U.append(toks)
    return U
def seg(c):
    n=len(c); ok=[True]+[False]*n
    for i in range(n):
        if not ok[i]: continue
        for j in range(i+1,min(n,i+MAXW)+1):
            p=c[i:j]
            if p in L or (COUPE and ((i==0 and p in SUF) or (j==n and p in PRE))): ok[j]=True
    return ok[n]
def readable(u,K):
    sets=[]
    for alts in u:
        s=set()
        for a in alts: s|=set(K.get(a,[]))
        if not s: return False
        sets.append(s)
    cands={''}
    for s in sets:
        cands={c+x for c in cands for x in s}
        if len(cands)>20000: cands=set(list(cands)[:20000])
    return any(seg(norm(c)) for c in cands)
def S(U,K): return sum(readable(u,K) for u in U)/len(U)
if __name__=='__main__':
    for p in sys.argv[1:]:
        U=units(p); r=S(U,K); ks=list(K); vs=[K[k] for k in ks]; rng=random.Random(20261210); W=[]
        for i in range(200):
            v=vs[:]; rng.shuffle(v); W.append(S(U,dict(zip(ks,v))))
        W.sort(); print(p,'COUPE',int(COUPE),'unités',len(U),'S=%.3f'%r,'témoins médiane %.3f max %.3f'%(W[100],W[-1]),'écart %.3f'%(r-W[-1]),
              'PASS' if r>=0.85 and r>=W[-1]+0.30 else 'FAIL')
