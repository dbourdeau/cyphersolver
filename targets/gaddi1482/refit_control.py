"""Shuffled-refit control for the gaddi1482 key, with many draws (B. Dudout's review of PR #1661, 15 Dec 2026).

Two controls, each run on N shuffles of the ciphertext (default 200), in parallel:

  A  docs/_validate.py null 2, unchanged but with N shuffles instead of 6: validation.tsv, its key K, the XLIX 8 read
     tokens shuffled (gaps kept in place), a key annealed onto them by length-preserving swaps of K's values, best of
     2 restarts (from K and from a scrambled K), the same iterations as _validate.py. Compared with K's score on the
     real text (it-cinquecento, order 4, no spaces).

  B  the fit as it was made (solve.py): the values read from the gloss of XLVIII 5 fixed (fixed.tsv without the
     signs whose key.tsv source is "nov" only), every other sign annealed over the letters with the Italian 5-gram
     model, polyphonic signs chosen per occurrence. Run on the real cipher segments (XLIX 8 and XLVIII 5) and on N
     copies with the tokens shuffled across the segments (segment lengths kept). Score = solve.py's total
     log-probability divided by the tokens. Same iterations and restarts on the real text and on each shuffle.

  C  as B, but only the tokens of the signs not fixed by the gloss are shuffled, among their own positions; the
     gloss signs stay in place. Tests the November extension of the key on its own.

python refit_control.py [N] [--only A|B|C]      writes refit_control.json"""
import os, sys, json, random, math, collections, time
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'docs')); sys.path.insert(0, HERE); sys.path.insert(0, ROOT)

# ------------------------------------------------------------------ A: _validate.py null 2
_A = {}
def setup_a():
    import _validate as V
    head, toks, vals = V.read_pairs(os.path.join(HERE, 'validation.tsv'))
    sc = V.Scorer(head['model'], head.get('norm'))
    isread = lambda v: bool(v) and v != '?'
    read = [(t, v) for t, v in zip(toks, vals) if isread(v)]
    gaps = [not isread(v) for v in vals]
    by_type = collections.defaultdict(collections.Counter)
    for t, v in read: by_type[t][v] += 1
    types = sorted(by_type)
    K = {t: by_type[t].most_common(1)[0][0] for t in types}
    inventory = [sc.enc('' if K[t] == '-' else K[t]) for t in types]
    tix = {t: i for i, t in enumerate(types)}
    it = iter([t for t, _ in read])
    seq = [-1 if g else tix[next(it)] for g in gaps]
    seq = [x for i, x in enumerate(seq) if x >= 0 or i == 0 or seq[i - 1] >= 0]
    nb = V.neighbours(inventory)
    keyK = list(range(len(types)))
    real = sc.per_char([inventory[i] if i >= 0 else None for i in seq])[0]
    _A.update(V=V, sc=sc, inventory=inventory, seq=seq, nb=nb, keyK=keyK, real=real, types=types,
              iters=V.effort(len(types), False))

def draw_a(seed):
    if not _A: setup_a()
    V, sc, inv, seq, nb, keyK = (_A[k] for k in ('V', 'sc', 'inventory', 'seq', 'nb', 'keyK'))
    rng = random.Random(seed)
    def scramble(key):
        key = key[:]
        for cls in {tuple(sorted([i] + nb[i])) for i in range(len(key)) if nb[i]}:
            v = [key[i] for i in cls]; rng.shuffle(v)
            for i, x in zip(cls, v): key[i] = x
        return key
    vals = [x for x in seq if x >= 0]; rng.shuffle(vals); it = iter(vals)
    sh = [next(it) if x >= 0 else -1 for x in seq]
    return max(V.anneal(sc, sh, inv, keyK if r == 0 else scramble(keyK), _A['iters'], rng, nb=nb)[0] for r in range(2))

def power_a(seed):
    if not _A: setup_a()
    V, sc, inv, seq, nb, keyK = (_A[k] for k in ('V', 'sc', 'inventory', 'seq', 'nb', 'keyK'))
    rng = random.Random(seed)
    key = keyK[:]
    for cls in {tuple(sorted([i] + nb[i])) for i in range(len(key)) if nb[i]}:
        v = [key[i] for i in cls]; rng.shuffle(v)
        for i, x in zip(cls, v): key[i] = x
    return V.anneal(sc, seq, inv, key, _A['iters'], rng, nb=nb)[0]

# ------------------------------------------------------------------ B: solve.py fit, gloss values fixed
B_ITERS, B_RESTARTS = 40000, 4                      # solve.py's defaults
def gloss_fixed():
    import solve
    fx = solve.load_fixed()
    src = {}
    for ln in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        if ln.startswith('#') or not ln.strip(): continue
        p = ln.rstrip('\n').split('\t'); src[p[0]] = p[2] if len(p) > 2 else ''
    return {t: v for t, v in fx.items() if src.get(t, '').startswith('gloss')}

def fit_b(args):
    seed, shuffle = args
    import solve
    segs = solve.segments(solve.read_lines())
    if shuffle == 'free':                           # C: only the signs outside the gloss move, among their own places
        rng = random.Random(20_000 + seed); g = gloss_fixed()
        pos = [(i, j) for i, (_, s) in enumerate(segs) for j, t in enumerate(s) if t not in g]
        toks = [segs[i][1][j] for i, j in pos]; rng.shuffle(toks)
        segs = [(k, list(s)) for k, s in segs]
        for (i, j), t in zip(pos, toks): segs[i][1][j] = t
    elif shuffle:
        rng = random.Random(10_000 + seed)
        toks = [t for _, s in segs for t in s]; rng.shuffle(toks); it = iter(toks)
        segs = [(k, [next(it) for _ in s]) for k, s in segs]
    fixed = gloss_fixed()
    n = sum(len(s) for _, s in segs)
    best = max(solve.anneal(segs, fixed, B_ITERS, seed=seed * B_RESTARTS + r)[0] for r in range(B_RESTARTS))
    return best / n

def stats(xs, real):
    m = sum(xs) / len(xs); sd = (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5
    return dict(n=len(xs), mean=round(m, 4), sd=round(sd, 4), min=round(min(xs), 4), max=round(max(xs), 4),
                real=round(real, 4), z=round((real - m) / sd, 2) if sd else None,
                exceed=sum(x >= real for x in xs), p=round((sum(x >= real for x in xs) + 1) / (len(xs) + 1), 4))

if __name__ == '__main__':
    a = sys.argv[1:]
    N = int(a[0]) if a and a[0].isdigit() else 200
    only = a[a.index('--only') + 1] if '--only' in a else None
    out_p = os.path.join(HERE, 'refit_control.json')
    out = json.load(open(out_p, encoding='utf8')) if os.path.exists(out_p) else {}
    procs = max(1, (os.cpu_count() or 2) - 2)
    with Pool(procs) as pool:
        if only in (None, 'A'):
            t0 = time.time(); setup_a()
            xs = pool.map(draw_a, range(1, N + 1))
            pw = pool.map(power_a, range(1001, 1021))
            r = stats(xs, _A['real'])
            r.update(power_mean=round(sum(pw) / len(pw), 4), power_max=round(max(pw), 4), power_n=len(pw),
                     iters=_A['iters'], restarts=2, tokens=sum(x >= 0 for x in _A['seq']), types=len(_A['types']),
                     model='it-cinquecento order 4', seconds=round(time.time() - t0), draws=xs)
            out['A_validate_null2'] = r
            print('A', {k: v for k, v in r.items() if k != 'draws'})
        if only in (None, 'B'):
            t0 = time.time()
            res = pool.map(fit_b, [(s, False) for s in range(1, 9)] + [(s, True) for s in range(1, N + 1)])
            real_runs, xs = res[:8], res[8:]
            r = stats(xs, min(real_runs))       # the weakest real fit against every shuffled fit
            r.update(real_runs=[round(x, 4) for x in real_runs], iters=B_ITERS, restarts=B_RESTARTS,
                     fixed_signs=sorted(gloss_fixed()), model='it-cinquecento order 5 (solve.py)',
                     seconds=round(time.time() - t0), draws=[round(x, 4) for x in xs])
            out['B_solve_refit'] = r
            print('B', {k: v for k, v in r.items() if k != 'draws'})
        if only in (None, 'C'):
            t0 = time.time()
            real_runs = out.get('B_solve_refit', {}).get('real_runs') or pool.map(fit_b, [(s, False) for s in range(1, 9)])
            xs = pool.map(fit_b, [(s, 'free') for s in range(1, N + 1)])
            r = stats(xs, min(real_runs))
            r.update(real_runs=[round(x, 4) for x in real_runs], iters=B_ITERS, restarts=B_RESTARTS,
                     moved='tokens of the signs not fixed by the gloss, shuffled among their own positions',
                     model='it-cinquecento order 5 (solve.py)', seconds=round(time.time() - t0), draws=[round(x, 4) for x in xs])
            out['C_free_signs_shuffled'] = r
            print('C', {k: v for k, v in r.items() if k != 'draws'})
    json.dump(out, open(out_p, 'w', encoding='utf8'), indent=1)
