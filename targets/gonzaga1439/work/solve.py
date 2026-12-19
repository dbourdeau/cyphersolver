# Homophonic anneal over sibling (691-694, 900-px pass) + c. 215 (native pass), anchored by gloss cribs.
import re, sys, random, collections, json
sys.path.insert(0, 'C:/Users/dbour/cypher')
from lang import lm
import numpy as np
M = lm.load('it-cinquecento', order=4, spaces=False)
D = 'C:/Users/dbour/cypher/targets/gonzaga1439/'
def norm(toks):
    out=[]; i=0
    while i < len(toks):
        t=toks[i]
        if t=='o' and toks[i+1:i+3]==['f','f']: out.append('OFF'); i+=3; continue
        if t=='o' and i+1<len(toks) and toks[i+1]=='X2': out.append('OFF'); i+=2; continue
        if t=='X2': out.append('OFF'); i+=1; continue
        if t in (',','.','-','?',')') : i+=1; continue
        pass
        out.append(t); i+=1
    return out
def runs(path, pat):
    R=[]
    for l in open(path,encoding='utf-8'):
        if l.startswith('# uncertain'): break
        mm=re.match(pat,l)
        if not mm: continue
        body=re.sub(r'\{[^}]*\}',' BRK ',mm.group(1)).replace('/',' ')
        cur=[]
        for t in body.split()+['BRK']:
            if t=='BRK' or t.startswith('n:'):
                if cur: R.append(norm(cur)); cur=[]
            else: cur.append(t)
    return [r for r in R if r]
sib=runs(D+'sibling_transcription.txt', r'\d+\.\d+ C: (.*)')
tgt=runs(D+'transcription_v2.txt', r'215\.\d+ (?!changes:)(.*)')
allr=sib+tgt
cnt=collections.Counter(x for r in allr for x in r)
signs=[s for s,_ in cnt.most_common()]
L='abcdefghilmnopqrstuz'
import json as _j
anch=_j.load(open('C:/Users/dbour/cypher/targets/gonzaga1439/work/key_manual.json'))
fixed = set(anch) if '--anch' in sys.argv else set()
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 1)
def score(key, R):
    return sum(M.score(''.join(key[x] for x in r)) for r in R if len(r)>1)
def solve(R, iters=40000):
    key={s:(anch[s] if s in fixed else rng.choice('eaoinrltsc')) for s in signs}
    cur=score(key,R); best=(cur,dict(key)); T=8.0
    free=[s for s in signs if s not in fixed and cnt[s]>=3]
    for it in range(iters):
        s=rng.choice(free); old=key[s]; key[s]=rng.choice(L)
        sc=score(key,R)
        if sc>cur or rng.random()<np.exp((sc-cur)/T): cur=sc
        else: key[s]=old
        if cur>best[0]: best=(cur,dict(key))
        T=max(0.3,T*0.99985)
    return best
if __name__=='__main__':
    R=[r for r in allr if len(r)>1]
    sc,key=solve(R, int(sys.argv[2]) if len(sys.argv)>2 else 30000)
    nl=sum(len(r) for r in R)
    print('score/char', sc/nl)
    print(json.dumps({s:key[s] for s in signs if cnt[s]>=3}, ensure_ascii=False))
    for r in tgt: print(''.join(key[x] for x in r))
