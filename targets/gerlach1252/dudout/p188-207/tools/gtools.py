"""Outils gerlach1252 p188-207 : décodage key_v2, lexique, statistique S (accord caractères au mot attesté le plus proche)."""
import re, unicodedata, random
def load_key(path):
    key={}
    for l in open(path,encoding='utf-8'):
        if not l.strip() or l.startswith('#'): continue
        f=l.rstrip('\n').split('\t')
        if f[0]=='letter': continue
        key[f[1]]=f[0]
    return key
def load_blind(path):
    rows=[]
    for i,l in enumerate(open(path,encoding='utf-8')):
        if i==0: continue
        f=l.rstrip('\n').split('\t')
        while len(f)<6: f.append('')
        rows.append(dict(scan=f[0],page=f[1],line=f[2],tokens=f[3],clear=f[4],notes=f[5]))
    return rows
def words(rows,key):
    """Mots décodés (listes de lettres) ; un mot contenant # [...] {..} ou un libellé hors clé -> None (exclu)."""
    out=[];cur=[];bad=False
    def flush():
        nonlocal cur,bad
        if cur: out.append(None if bad else ''.join(cur))
        cur=[];bad=False
    for r in rows:
        toks=r['tokens'].split()
        if not toks: flush(); continue
        cont = toks[-1]=='='
        for t in toks:
            if t=='=': continue
            if t in (',','.',';',':'): flush(); continue
            if t.startswith('{') or t.startswith('[') or t.endswith('}') or t.endswith(']') or t=='#':
                bad=True; continue
            lab=t.rstrip('?')
            if lab in key: cur.append(key[lab])
            else: bad=True
        if not cont: flush()
    flush()
    return out
def norm(s):
    s=unicodedata.normalize('NFKD',s.lower())
    s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('v','u').replace('j','i')
def build_lexicon(paths):
    lex=set()
    for p in paths:
        txt=open(p,encoding='utf-8').read()
        txt=re.sub(r'\[[^\]]*\]',lambda m: m.group(0)[1:-1] if len(m.group(0))<12 else ' ',txt)
        for w in re.split(r'[^A-Za-zÀ-ÿſ]+',txt.replace('ſ','s')):
            n=norm(w)
            if n: lex.add(n)
    return lex
def deletes(w,d):
    res={w};frontier={w}
    for _ in range(d):
        nf=set()
        for x in frontier:
            for i in range(len(x)): nf.add(x[:i]+x[i+1:])
        res|=nf;frontier=nf
    return res
def lev(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1):
            c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
class Scorer:
    def __init__(self,lex,D=2):
        self.D=D;self.idx={};self.cache={}
        for w in lex:
            for x in deletes(w,D): self.idx.setdefault(x,[]).append(w)
    def dist(self,w):
        if w in self.cache: return self.cache[w]
        best=len(w)
        cands=set()
        for x in deletes(w,self.D): cands.update(self.idx.get(x,()))
        for c in cands:
            d=lev(w,c)
            if d<best: best=d
        best=min(best,len(w)) if best<=self.D else len(w)
        self.cache[w]=best; return best
    def S(self,ws):
        ws=[w for w in ws if w]
        tot=sum(len(w) for w in ws); bad=sum(self.dist(w) for w in ws)
        return 1-bad/tot, len(ws), tot
def witnesses(key,n,seed):
    labs=sorted(key); vals=[key[l] for l in labs]; rng=random.Random(seed); out=[]
    for _ in range(n):
        v=vals[:]; rng.shuffle(v); out.append(dict(zip(labs,v)))
    return out
