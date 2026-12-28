"""Anneal the Malines cipher letting each sign stand for a letter or a common two-letter group.

    python targets/bayard1530/anneal_syl.py <transcription.md> [--pin x=po,N=ur,b=a] [--restarts N] [--iters N]

Same input as anneal.py. The score is the mean 5-gram log-probability per plaintext letter (fr-1530-despatches), so
two-letter values are not rewarded for length; at most a quarter of the sign kinds may take a two-letter value.
"""
import sys, re, random, math, argparse, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from anneal import read, parse_lines, CODE
from lang import lm

BIGRAMS = ('es en an on ou ur er re ar ra or ro de le la qu ne te nt st ce co un in it is us ui ai au eu oi '
           'pa po pe pr me ma mo mi ue li lo se si so su ve vo ti to ta').split()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('--lines'); ap.add_argument('--pin', default='')
    ap.add_argument('--restarts', type=int, default=6); ap.add_argument('--iters', type=int, default=100000)
    ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(); random.seed(a.seed)
    rows = read(a.file, parse_lines(a.lines) if a.lines else None)
    M = lm.load('fr-1530-despatches', order=5, spaces=False)
    letters = [c for c in M.alpha if c.isalpha()]
    vals = letters + BIGRAMS
    toks = [t for _, r in rows for t in r]
    syms = sorted({t for t in toks if not t.startswith('{')})
    ix = {s: i for i, s in enumerate(syms)}
    seq = [CODE.get(t, '') if t.startswith('{') else ix[t] for t in toks]
    pins = {}
    for p in filter(None, a.pin.split(',')):
        s, v = p.split('='); pins[ix[s]] = v
    maxbi = len(syms) // 4
    def plain(k): return ''.join(x if isinstance(x, str) else k[x] for x in seq)
    def score(k):
        if sum(len(v) > 1 for i, v in enumerate(k) if i not in pins) > maxbi: return -1e9
        x = M.encode(plain(k)); return M.score_idx(x) / len(x)
    best = None
    for r in range(a.restarts):
        k = [random.choice('eaisnrtoulcdmp') for _ in syms]
        for s, v in pins.items(): k[s] = v
        s = score(k); T = 0.08; free = [i for i in range(len(syms)) if i not in pins]
        for it in range(a.iters):
            j = random.choice(free); old = k[j]
            k[j] = random.choice(letters) if random.random() < 0.75 else random.choice(BIGRAMS)
            s2 = score(k)
            if s2 >= s or random.random() < math.exp((s2 - s) / T): s = s2
            else: k[j] = old
            T = max(0.0015, T * 0.99993)
        print(f'restart {r}: {s:.3f}  {plain(k)[:160]}', flush=True)
        if best is None or s > best[0]: best = (s, list(k))
    s, k = best
    print(f'\nBEST {s:.3f} per letter, {len(syms)} kinds')
    print(' '.join(f'{sym}={k[i]}' for i, sym in enumerate(syms)))
    for key, r in rows:
        print(f'L{key[0]}.{key[1]:<3}', ''.join(CODE.get(t, '[' + t + ']') if t.startswith('{') else k[ix[t]] for t in r))

if __name__ == '__main__':
    main()
