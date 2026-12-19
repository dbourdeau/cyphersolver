"""Homophonic substitution anneal for MAP LXXII 213-214 (medici1490).

Each cipher sign maps to one plaintext letter (many signs may share a letter); optional null signs.
Score: lang/ it-cinquecento, order 4 (or 5), no spaces, early norm.
Usage: python anneal.py ct_file [--drop / H] [--restarts N] [--iters N] [--order 4] [--seed S]
"""
import os, sys, math, random, argparse, collections
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm

ap = argparse.ArgumentParser()
ap.add_argument('ct')
ap.add_argument('--drop', nargs='*', default=[])
ap.add_argument('--restarts', type=int, default=8)
ap.add_argument('--iters', type=int, default=60000)
ap.add_argument('--order', type=int, default=4)
ap.add_argument('--model', default='it-cinquecento')
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--lam', type=float, default=1.0)
ap.add_argument('--fix', default='', help='sign=letter,sign=letter')
ap.add_argument('--docs', default='213r,214r')
a = ap.parse_args()

m = lm.load(a.model, order=a.order, spaces=False)
A = m.A
lines = []
for l in open(a.ct, encoding='utf8'):
    if '\t' not in l: continue
    tag, t = l.rstrip('\n').split('\t', 1)
    if tag.split()[0] not in a.docs.split(','): continue
    lines.append((tag, [s for s in t.split() if s not in a.drop and s != '?' and not s.startswith('[')]))
seq = [s for _, t in lines for s in t]
syms = sorted(set(seq), key=lambda s: -seq.count(s))
si = {s: i for i, s in enumerate(syms)}
x = np.array([si[s] for s in seq])
S = len(syms)
print(f'{len(seq)} tokens, {S} signs', file=sys.stderr)

uni = np.exp(m.lp[:A]) if False else None
# unigram letter freq from the model's corpus is not stored; use the freq order of Italian
ITF = 'eaoinlrtscdpumvghfbqz'
order_letters = [m.index[c] for c in ITF if c in m.index]


IT = dict(e=11.8,a=11.7,i=11.3,o=9.8,n=6.9,r=6.4,l=6.5,t=5.6,s=5.0,c=4.5,d=3.7,p=3.0,u=3.0,m=2.5,
          g=1.6,f=1.1,b=0.9,h=1.0,q=0.5,z=0.8,x=0.05,y=0.02,k=0.02,w=0.02)
FR = dict(e=15.5,s=8.0,a=7.6,i=7.5,t=7.2,n=7.0,r=6.6,u=6.6,l=5.5,o=5.3,d=3.7,c=3.3,m=3.0,p=3.0,q=1.4,v=1.6,f=1.1,b=0.9,g=1.0,h=0.8,x=0.4,z=0.2,y=0.3)
LA = dict(e=11.4,i=11.0,a=8.9,u=8.5,t=8.0,s=7.6,r=6.7,n=6.3,o=5.4,m=5.4,c=3.9,l=3.1,p=3.0,d=2.8,q=1.5,b=1.6,g=1.2,f=0.9,h=0.7,x=0.6)
TAB = {'it': IT, 'fr': FR, 'la': LA}[a.model[:2] if a.model[:2] in ('fr','la') else 'it']
pexp = np.array([TAB.get(c, 0.05) for c in m.alpha]); pexp /= pexp.sum()
N = len(seq)
def score(key):
    p = key[x]
    cnt = np.bincount(p, minlength=A) + 0.01
    q = cnt / cnt.sum()
    kl = float((q * np.log(q / pexp)).sum())
    return m.score_idx(p) - a.lam * N * kl


rng = random.Random(a.seed)
best_all = None
for r in range(a.restarts):
    key = np.array([order_letters[i % len(order_letters)] if rng.random() < 0.5 else rng.randrange(A)
                    for i in range(S)])
    fixed = {}
    for kv in filter(None, a.fix.split(',')):
        sg, lt = kv.split('=')
        if sg in si: fixed[si[sg]] = m.index[lt]
    for i, v in fixed.items(): key[i] = v
    free = [i for i in range(S) if i not in fixed]
    cur = score(key); best = (cur, key.copy())
    T0 = 30.0
    for it in range(a.iters):
        T = T0 * (1 - it / a.iters) + 0.5
        s = rng.choice(free)
        old = key[s]
        if rng.random() < 0.15:
            s2 = rng.choice(free)
            key[s], key[s2] = key[s2], key[s]
            new = score(key)
            if new >= cur or rng.random() < math.exp((new - cur) / T):
                cur = new
            else:
                key[s2], key[s] = key[s], old
            continue
        key[s] = rng.randrange(A)
        new = score(key)
        if new >= cur or rng.random() < math.exp((new - cur) / T):
            cur = new
        else:
            key[s] = old
        if cur > best[0]:
            best = (cur, key.copy())
    pc = m.score_idx(best[1][x]) / max(1, len(seq) - a.order + 1)
    txt = ''.join(m.alpha[k] for k in best[1][x])
    print(f'restart {r}: {pc:.3f}/char  {txt[:120]}')
    if best_all is None or best[0] > best_all[0]:
        best_all = best
key = best_all[1]
print('BEST per char', best_all[0] / (len(seq) - a.order + 1))
print('key:', ' '.join(f'{s}={m.alpha[key[si[s]]]}' for s in syms))
pos = 0
for tag, t in lines:
    print(tag, ''.join(m.alpha[key[si[s]]] for s in t))
