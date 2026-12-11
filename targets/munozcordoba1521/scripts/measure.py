"""Mesure Muñoz de Córdoba 1521. Unité = groupe chiffré (entre ' / ') d'au moins 3 signes hors points.
Lisible si le déchiffrement (toute valeur de la clé ; doute a|b : l'une ou l'autre forme) se segmente entièrement
en mots du lexique normalisé (lexique_base.txt + lexique_verbes.txt + pluriels s/es des noms de base).
Signe hors clé, ? ou X non valorisé -> unité illisible. S = part d'unités lisibles.
Témoins : 200 permutations des ensembles de valeurs entre les signes de la clé (graine 20261210)."""
import sys,re,random,unicodedata
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    w=w.replace('ç','c').replace('z','c').replace('v','u').replace('y','i').replace('j','x').replace('h','')
    return re.sub(r'(.)\1+',r'\1',w)
L=set()
for f in ['lexique_base.txt','lexique_verbes.txt']:
    for w in open(f).read().split():
        n=norm(w); L.add(n)
        if f=='lexique_base.txt': L.add(norm(w+'s')); L.add(norm(w+'es'))
L.discard('')
MAXW=max(map(len,L))
K={}
for l in open('KEY-MC1-gel.tsv',encoding='utf-8'):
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
def readable(u,K):
    sets=[]
    for alts in u:
        s=set()
        for a in alts: s|=set(K.get(a,[]))
        if not s: return False
        sets.append(s)
    # strings: expand with collapse handled by DP over letters; generate all candidate strings (bounded)
    cands={''}
    for s in sets:
        cands={c+x for c in cands for x in s}
        if len(cands)>20000: cands=set(list(cands)[:20000])
    for c in cands:
        c=norm(c); n=len(c); ok=[True]+[False]*n
        for i in range(n):
            if ok[i]:
                for j in range(i+1,min(n,i+MAXW)+1):
                    if c[i:j] in L: ok[j]=True
        if ok[n]: return True
    return False
def S(U,K): return sum(readable(u,K) for u in U)/len(U)
if __name__=='__main__':
    for p in sys.argv[1:]:
        U=units(p); r=S(U,K); ks=list(K); vs=[K[k] for k in ks]; rng=random.Random(20261210); W=[]
        for i in range(200):
            v=vs[:]; rng.shuffle(v); W.append(S(U,dict(zip(ks,v))))
        W.sort(); print(p,'unités',len(U),'S=%.3f'%r,'témoins médiane %.3f max %.3f'%(W[100],W[-1]),'écart %.3f'%(r-W[-1]),
              'PASS' if r>=0.85 and r>=W[-1]+0.30 else 'FAIL')
