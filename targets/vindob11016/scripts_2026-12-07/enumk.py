import sys, itertools, math, collections, json
sys.path.insert(0,'.')
from anneal import cl, wordset, logf, suffixes
from run1g import G
sys.stdout.reconfigure(encoding='utf-8')
FIX = {'T':'ا','S6':'و','C':'ر','B':'د','X':'ت','A':'ع','H':'ب'}
CH = {'V':'زن','W':'كن','Z':'مجدهي','K':'دمفك','M':'يظس','P':'كب','KK':'فش','LT':'هضنص',
      'I':'صطا','SL':'طومب','E8':'حو','XB':'تشع','D':'علنو','Q':'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'[:0] or 'ا'}
PEROCC = {'R':'له'}   # chosen independently at each occurrence
def wscore(dec, partial):
    if not partial:
        if dec in wordset: return logf[dec] + 6
        return cl(dec) - 6
    best = -1e9
    if dec in wordset: best = logf[dec]+6
    if dec in suffixes: best = max(best, suffixes[dec]+3)
    return max(best, cl(dec,start=False)-6)
classes = sorted(CH)
gcache = [dict() for _ in G]
gdeps = [sorted({s for s in g if s in CH}) for g,_ in G]
def gbest(i, assign):
    key = tuple(assign[c] for c in gdeps[i])
    c = gcache[i]
    if key in c: return c[key]
    g, p = G[i]
    opts = []
    for s in g:
        if s == '*': opts.append('ا')  # placeholder
        elif s in FIX: opts.append(FIX[s])
        elif s in PEROCC: opts.append(PEROCC[s])
        else: opts.append(assign[s])
    best = (-1e9, '')
    for combo in itertools.product(*opts):
        d = ''.join(combo)
        sc = wscore(d, p)
        if sc > best[0]: best = (sc, d)
    c[key] = best
    return best
used = sorted({s for g,_ in G for s in g if s in CH})
print('classes enumerated', used, file=sys.stderr)
top = []
import heapq
for vals in itertools.product(*[CH[c] for c in used]):
    a = dict(zip(used, vals))
    tot = 0; decs = []
    for i in range(len(G)):
        sc, d = gbest(i, a); tot += sc; decs.append(d)
    # penalize homophones among enumerated + fixed
    allv = list(FIX.values()) + list(vals)
    cnt = collections.Counter(allv)
    tot -= 2*sum(v-1 for v in cnt.values())
    if len(top) < 30: heapq.heappush(top, (tot, decs, a))
    elif tot > top[0][0]: heapq.heapreplace(top, (tot, decs, a))
for tot, decs, a in sorted(top, key=lambda x:-x[0])[:15]:
    print(round(tot,1), ' | '.join(d + ('~' if G[i][1] else '') for i,d in enumerate(decs)))
    print('    ', ' '.join(f'{k}={v}' for k,v in a.items()))
