# Lexical-coverage metric (no gloss available). Usage: measure.py PORTION KEY [--calib]
import sys,json,random,re,collections
sys.path.insert(0,'/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/courtin-1657/tools')
from common import load_segments,norm,CORPUS
def lexicon():
    words=re.findall(r'[a-z]+',re.sub(r'[^a-z ]',' ',' '.join(norm(w) for w in open(CORPUS,encoding='utf8',errors='replace').read().split())))
    c=collections.Counter(words)
    L={w for w,n in c.items() if n>=3 and len(w)>=2}
    L|={'a','y','duquesne','dannemarc','dannemarck','sund','elbe','wrangel','danois','danoise'}
    return L
def coverage(strings,L,maxw=20):
    tot=cov=0
    for s in strings:
        n=len(s); best=[0]*(n+1)
        for i in range(1,n+1):
            b=best[i-1]
            for j in range(max(0,i-maxw),i):
                w=s[j:i]
                if '#' not in w and w in L: b=max(b,best[j]+len(w))
            best[i]=b
        tot+=n; cov+=best[n]
    return cov/tot
def decode(segs,key): return [''.join(norm(key[t]) if t in key else '#' for t in s) for s in segs]
if __name__=='__main__':
    segs=load_segments(sys.argv[1]); key=json.load(open(sys.argv[2])); L=lexicon()
    S=coverage(decode(segs,key),L)
    rnd=random.Random(20261202); units=sorted(key); vals=[key[u] for u in units]; ctl=[]
    for i in range(200):
        v=vals[:]; rnd.shuffle(v); ctl.append(coverage(decode(segs,dict(zip(units,v))),L))
    mx=max(ctl); mean=sum(ctl)/len(ctl)
    print(f'S={S:.4f} controls max={mx:.4f} mean={mean:.4f} n=200')
    print('decoded:',' | '.join(decode(segs,key)))
    ok=S>=0.85 and S>=mx+0.30
    print('PASS' if ok else 'FAIL', f'(seuil 0.85 ; marge {S-mx:+.4f}, requise +0.30)')
