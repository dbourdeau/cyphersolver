"""Mesure de couverture lexicale (PREREG-GC2979 + AVENANT-A1).
usage: python3 -I m_cov.py key.tsv delta.tsv lexique.txt transcription.txt [--controls N --seed S]"""
import sys, random, unicodedata, json
sys.path.insert(0, __file__.rsplit('/',1)[0])
import dec
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if 'a'<=c<='z')
def segments(lines,k,V):
    segs=[]
    for toks in lines:
        cur=''
        for t in toks:
            dec.V=V; v=dec.val(t,k)
            if v is None or v.startswith('#') or v.startswith('='):
                if cur: segs.append(cur); cur=''
                continue
            cur+=norm(v)
        if cur: segs.append(cur)
    return segs
def cover(seg,lex,maxlen):
    n=len(seg); best=[0]*(n+1)
    for i in range(1,n+1):
        b=best[i-1]
        for L in range(1,min(maxlen,i)+1):
            w=seg[i-L:i]
            if w in lex: b=max(b,best[i-L]+L)
        best[i]=b
    return best[n]
def score(segs,lex,maxlen):
    tot=sum(len(s) for s in segs); cov=sum(cover(s,lex,maxlen) for s in segs)
    return cov/tot if tot else 0.0, tot
def load_lines(p):
    out=[]
    for l in open(p,encoding='utf8'):
        if l.strip() and not l.startswith('#'): out.append(l.split()[1:])
    return out
def permuted(k,V,rng):
    k2={kind:dict(d) for kind,d in k.items()}
    for kind in ('base','bare','word'):
        keys=list(k2.get(kind,{})); vals=[k2[kind][x] for x in keys]; rng.shuffle(vals)
        k2[kind]=dict(zip(keys,vals))
    vk=list(V); vv=[V[x] for x in vk]; rng.shuffle(vv)
    return k2, dict(zip(vk,vv))
if __name__=='__main__':
    a=sys.argv; k=dec.merge(dec.load(a[1]),dec.load(a[2]))
    lex=set(norm(w) for w in open(a[3],encoding='utf8').read().split())
    lex={w for w in lex if len(w)>=2 or w in ('e','a','o','i')}
    maxlen=max(map(len,lex)); lines=load_lines(a[4])
    V0=dict(dec.V)
    s,tot=score(segments(lines,k,V0),lex,maxlen)
    res={'S':round(s,4),'letters':tot}
    if '--controls' in a:
        n=int(a[a.index('--controls')+1]); seed=int(a[a.index('--seed')+1]); rng=random.Random(seed)
        cs=[]
        for _ in range(n):
            k2,V2=permuted(k,V0,rng); cs.append(score(segments(lines,k2,V2),lex,maxlen)[0])
        cs.sort(); res.update({'controls':n,'seed':seed,'best_control':round(cs[-1],4),'median_control':round(cs[n//2],4)})
    print(json.dumps(res))
