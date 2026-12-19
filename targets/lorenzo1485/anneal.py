"""Homophonic anneal of transcription.txt against an Italian n-gram model (lang/).
Tokens: '?x' -> x (best guess), bare '?' -> segment break; superscripts stripped; '-' dropped; clear words dropped.
Usage: python anneal.py [restarts] [--seed key.tsv] [--sides rv]
"""
import os, sys, re, random, math, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm

HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
R = int(args[0]) if args and args[0].isdigit() else 8
seed = None
if '--seed' in args: seed = args[args.index('--seed') + 1]
sides = args[args.index('--sides') + 1] if '--sides' in args else 'rv'

def load_tokens():
    segs = []
    for l in open(os.path.join(HERE, (args[args.index('--file')+1] if '--file' in args else 'transcription.txt')), encoding='utf8'):
        m = re.match(r'^([rv])\d+[LR]?:', l)
        if not m or m.group(1) not in sides: continue
        cur = []
        for t in l.split(':', 1)[1].split():
            if t.startswith('{'):
                if cur: segs.append(cur); cur = []
                continue
            b = t.split('^')[0]
            if b in ('-', ''): continue
            if b == '?':
                if cur: segs.append(cur); cur = []
                continue
            b = b.lstrip('?') or '?'
            if b == '∂': b = 'D'
            cur.append(b)
        if cur: segs.append(cur)
    return [s for s in segs if len(s) >= (2 if '--file' in args else 3)]

segs = load_tokens()
if '--shuffle' in args:
    random.seed(1); flat=[t for s_ in segs for t in s_]; random.shuffle(flat)
    out=[]; k=0
    for s_ in segs: out.append(flat[k:k+len(s_)]); k+=len(s_)
    segs=out
syms = sorted({t for s in segs for t in s})
idx = {s: i for i, s in enumerate(syms)}
S = [[idx[t] for t in s] for s in segs]
N = sum(len(s) for s in S)
model = lm.load('it-cinquecento', order=4, spaces=False)
ALPHA = 'abcdefghilmnopqrstuz'
freq = collections.Counter(t for s in S for t in s)

def dec(key):
    return [''.join(key[t] for t in s) for s in S]

IT = dict(a=.117,b=.010,c=.045,d=.037,e=.118,f=.011,g=.016,h=.012,i=.105,l=.065,m=.027,n=.069,o=.098,p=.030,q=.006,r=.064,s=.050,t=.061,u=.031,z=.009)
cnt = [freq[i] for i in range(len(syms))]
LAM = 3.0
def score(key):
    ng = sum(model.score_idx(model.encode(x)) for x in dec(key))
    q = collections.Counter()
    for i, c in enumerate(cnt): q[key[i]] += c
    kl = sum((c / N) * math.log((c / N) / IT[l]) for l, c in q.items() if c)
    return ng - LAM * N * kl

def run(init):
    key = list(init)
    cur = score(key); best = (cur, key[:])
    T = 20.0
    for it in range(30000):
        k2 = key[:]
        i = random.randrange(len(syms))
        k2[i] = random.choice(ALPHA)
        s2 = score(k2)
        if s2 > cur or random.random() < math.exp((s2 - cur) / T):
            key, cur = k2, s2
            if cur > best[0]: best = (cur, key[:])
        T = max(0.5, T * 0.9998)
    return best

if __name__ == '__main__':
    print('symbols', len(syms), 'tokens', N, 'segments', len(S))
    print(freq_list := [(syms[i], c) for i, c in freq.most_common(30)])
    seedkey = None
    if seed:
        sk = {}
        for l in open(seed, encoding='utf8'):
            if l.startswith('#') or not l.strip(): continue
            a, b = l.rstrip('\n').split('\t')[:2]; sk[a] = b
        seedkey = [sk.get(s, random.choice(ALPHA)) for s in syms]
        sc = score(seedkey)
        print('seed key score/char %.3f' % (sc / N))
        print(' | '.join(dec(seedkey)[:15]))
    results = []
    for r in range(R):
        init = seedkey if (seedkey and r % 2 == 0) else [random.choice(ALPHA) for _ in syms]
        b = run(init)
        results.append(b)
        print('restart %d  %.3f/char' % (r, b[0] / N), flush=True)
    results.sort(key=lambda x: -x[0])
    b = results[0]
    print('BEST %.3f/char' % (b[0] / N))
    print({syms[i]: b[1][i] for i in range(len(syms))})
    print(' | '.join(dec(b[1])[:25]))
