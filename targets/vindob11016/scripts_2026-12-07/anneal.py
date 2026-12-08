import sys, random, math, collections, json
sys.path.insert(0,'.')
from solve import freq, norm, words, logf
sys.stdout.reconfigure(encoding='utf-8')
LET = list('ابتثجحخدذرزسشصضطظعغفقكلمنهوي')
# char 4-gram model from word list (weighted) with boundaries
N=4
cnt = collections.Counter(); ctx = collections.Counter()
for w in words:
    c = freq[w]
    wt = math.log(1+c)
    s = '^'*(N-1)+w+'$'
    for i in range(N-1,len(s)):
        cnt[s[i-N+1:i+1]] += wt; ctx[s[i-N+1:i]] += wt
V=len(LET)+1
def cl(g, start=True):
    s=('^'*(N-1) if start else '')+g+'$'
    lp=0
    for i in range(N-1,len(s)):
        a=cnt.get(s[i-N+1:i+1],0); b=ctx.get(s[i-N+1:i],0)
        lp+=math.log((a+0.1)/(b+0.1*V))
    return lp
wordset=set(words)
suffixes=collections.defaultdict(float)
for w in words:
    for k in range(1,len(w)):
        suffixes[w[-k:]] = max(suffixes[w[-k:]], logf[w])
def gscore(dec, partial):
    if not partial:
        if dec in wordset: return logf[dec] + 6
        return cl(dec) - 4
    best = logf[dec]+6 if dec in wordset else -99
    if dec in suffixes: best=max(best, suffixes[dec]+3)
    return max(best, cl(dec,start=False)-4)
def score(mp, G):
    tot=0
    for g,p in G:
        dec=''.join(mp.get(s,'?') if s!='*' else 'ا' for s in g)
        tot+=gscore(dec,p)
    # homophone penalty
    c=collections.Counter(mp.values())
    tot -= 3*sum(v-1 for v in c.values())
    return tot
def anneal(G, fixed, iters=60000, T0=4.0, seed=0):
    rnd=random.Random(seed)
    classes=sorted({s for g,_ in G for s in g if s!='*'})
    free=[c for c in classes if c not in fixed]
    mp=dict(fixed)
    for c in free: mp[c]=rnd.choice(LET)
    cur=score(mp,G); best=(cur,dict(mp))
    for it in range(iters):
        T=T0*(1-it/iters)+0.05
        bak=dict(mp)
        c=rnd.choice(free)
        if rnd.random()<0.6 or len(free)<2: mp[c]=rnd.choice(LET)
        else:
            d=rnd.choice(free); mp[c],mp[d]=mp[d],mp[c]
        new=score(mp,G)
        if new>=cur or rnd.random()<math.exp((new-cur)/T):
            cur=new
            if cur>best[0]: best=(cur,dict(mp))
        else:
            mp=bak
    return best
def show(G,mp):
    return ' | '.join(''.join(mp.get(s,'?') if s!='*' else '_' for s in g)+('~' if p else '') for g,p in G)
