# -*- coding: utf-8 -*-
"""Simulated annealing on the free-keyword design (2 January 2027).

Each numerator (2-35) is taken as a row of an unknown keyword, its denominator
as a forward step in the alphabet.  Scores are mean trigram log-probabilities
against a Russian model built from the PSR readings and the notebook key pages.

Run: python anneal.py > anneal_output.txt
"""
import sys, math, random, glob, os, collections

sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(H)))  # <repo>
T = os.path.join(ROOT, 'targets')


def tpath(*parts):
    return os.path.join(T, *parts)


corp = []
for pat in ['psrnotebook1907/reading*.md', 'psrnotebook1907/decryption*.txt',
            'psrofficers1907/reading.md', 'psrfinland1907/reading*.md',
            'psrfinland1907/decryption.txt', 'srslips1907/reading*.md',
            'psrtransport1911/reading*.md', 'psrofficers1907/translation.md',
            'psrletter1908/reading*.md', 'psrodessa1912/reading*.md']:
    for f in glob.glob(tpath(pat)):
        corp.append(open(f, encoding='utf-8', errors='replace').read())
for f in glob.glob(tpath('psrnotebook1907', 'key-*.tsv')):
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('place'):
            continue
        p = ln.rstrip('\n').split('\t')
        if len(p) >= 2 and '/' in p[0]:
            corp.append(p[1])


def norm(s):
    s = s.lower()
    return ''.join(c for c in s if c in 'абвгдежзийклмнопрстуфхцчшщъыьѣэюя')


text = norm(' '.join(corp))
print('corpus letters', len(text))
cnt1 = collections.Counter(text)
cnt2 = collections.Counter(text[i:i + 2] for i in range(len(text) - 1))
cnt3 = collections.Counter(text[i:i + 3] for i in range(len(text) - 2))
V = len(cnt1) + 1


def lprob(c, ctx):
    return math.log((cnt3.get(ctx + c, 0) + 0.1) / (cnt2.get(ctx, 0) + 0.1 * V))


def score_text(t):
    t = norm(t)
    return sum(lprob(t[i], t[i - 2:i]) for i in range(2, len(t))) / (len(t) - 2)


print('check real:', round(score_text('онъ не пускался въ откровенныя бесѣды съ товарищами'), 3),
      'garb:', round(score_text('иеляпъокиэжпддвиыыеыоовосласеломтитао'), 3))

slip = """9/1 19/4 34/2 32/1 33/6 25/18 23/9
20/1 23/2 29/2
35/6 33/3 23/5 29/5 25/6 29/3 29/2 21/13
30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7
10/3 12/3 9/1 21/2 15/1 22/1 24/1
24/9 21/4 16/5 13/5 26/2""".split()
A28 = "абвгдежзиклмнопрстуфхцчшщыюя"
A35 = "абвгдежзиійклмнопрстуфхцчшщъыьѣэюя"


def run(A, toks, cyclic=False, iters=120000, restarts=8, seed=0):
    toks = [(int(t.split('/')[0]), int(t.split('/')[1])) for t in toks]
    nums = sorted(set(a for a, b in toks))
    best_all = None
    for r in range(restarts):
        rnd = random.Random(seed + r)
        base = {n: rnd.choice(A) for n in nums}

        def decode(base):
            out = []
            pen = 0
            for n, m in toks:
                i = A.index(base[n]) + m - 1
                if i >= len(A):
                    if cyclic:
                        i %= len(A)
                    else:
                        pen += 3
                        i = min(i, len(A) - 1)
                out.append(A[i])
            return ''.join(out), pen

        def sc(base):
            t, pen = decode(base)
            return score_text(t) - 0.3 * pen

        cur = sc(base)
        best = cur
        bb = dict(base)
        T0 = 1.2
        for it in range(iters):
            Temp = T0 * (1 - it / iters) + 0.02
            n = rnd.choice(nums)
            old = base[n]
            base[n] = rnd.choice(A)
            new = sc(base)
            if new >= cur or rnd.random() < math.exp((new - cur) / Temp):
                cur = new
                if new > best:
                    best = new
                    bb = dict(base)
            else:
                base[n] = old
        t, pen = decode(bb)
        if best_all is None or best > best_all[0]:
            best_all = (best, t, pen, bb)
    return best_all


for name, A, cyclic in [('A28 linear', A28, False), ('A28 cyclic', A28, True),
                        ('A35 linear', A35, False), ('A35 cyclic', A35, True)]:
    for skip in (True, False):
        toks = slip[1:] if skip else slip
        res = run(A, toks, cyclic, iters=60000, restarts=4, seed=1)
        print('%-12s skip=%d best=%.3f pen=%d %s' % (name, skip, res[0], res[2], res[1]))
