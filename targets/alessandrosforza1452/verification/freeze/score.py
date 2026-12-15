"""Character trigram score (PROTOCOL.md). Model: trigram counts inside words of it_lexicon_top30000.tsv
(upstream lang/lexicons/it.json.gz, top 30,000 by frequency), each word weighted by sqrt(frequency), word joined with
its neighbours not modelled; interpolated trigram/bigram/unigram (0.6/0.3/0.1); u=v, i=j."""
import math, collections
def load_model(p):
    c3 = collections.Counter(); c2 = collections.Counter(); c1 = collections.Counter()
    for ln in open(p, encoding='utf-8'):
        w, f = ln.rstrip('\n').split('\t'); wt = math.sqrt(float(f))
        w = ''.join(ch for ch in w.lower().replace('j', 'i').replace('v', 'u') if 'a' <= ch <= 'z')
        for i in range(len(w)):
            c1[w[i]] += wt
            if i >= 1: c2[w[i-1:i+1]] += wt
            if i >= 2: c3[w[i-2:i+1]] += wt
    n1 = sum(c1.values()); ctx2 = collections.Counter(); ctx1 = collections.Counter()
    for k, v in c3.items(): ctx2[k[:2]] += v
    for k, v in c2.items(): ctx1[k[:1]] += v
    def lp(a, b, ch):
        p1 = (c1[ch] + 1) / (n1 + 26)
        p2 = c2[b + ch] / ctx1[b] if b and ctx1[b] else 0
        p3 = c3[a + b + ch] / ctx2[a + b] if a and ctx2[a + b] else 0
        return math.log(0.6 * p3 + 0.3 * p2 + 0.1 * p1)
    return lp
def score(segs, lp):
    tot = 0.0; n = 0
    for s in segs:
        for i, ch in enumerate(s):
            if not 'a' <= ch <= 'z': continue
            tot += lp(s[i-2] if i >= 2 else '', s[i-1] if i >= 1 else '', ch); n += 1
    return (tot / n if n else -99.0), n
