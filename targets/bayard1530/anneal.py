"""Homophonic anneal of the Malines cipher with optional pinned values and code words.

    python targets/bayard1530/anneal.py <transcription.md> [--lines 7r.1-7r.21] [--pin K=a,b=a] [--restarts N]
        [--iters N] [--nulls] [--seed N]

Reads "L7r.n signs:" lines. Dividers (/), DOT and SL marks are dropped. "?" after a label is ignored.
Code words written plain ({Bellum}) are replaced by a fixed plaintext from CODE below, or dropped if unknown.
Each other sign gets one letter (or, with --nulls, possibly nothing). Scored with the fr-1530-despatches 5-gram model.
"""
import sys, re, random, math, argparse, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from lang import lm

CODE = {'{Bellum}': 'lempereur'}
DROP = {'/', 'DOT', 'SL', '[?]', '—'}

def read(path, lines=None):
    rows = []
    for l in open(path, encoding='utf8'):
        m = re.match(r'\s*L(7[rv])\.(\d+)\s+signs:\s*(.*)', l)
        if not m: continue
        page, n, body = m.group(1), int(m.group(2)), m.group(3)
        body = re.sub(r'\(.*?\)', ' ', body)
        if lines and (page, n) not in lines: continue
        toks = [t.rstrip('?') for t in body.split()]
        rows.append(((page, n), [t for t in toks if t and t not in DROP]))
    return rows

def parse_lines(spec):
    out = set()
    for part in spec.split(','):
        a, b = part.split('-') if '-' in part else (part, part)
        pa, na = a.split('.'); pb, nb = b.split('.')
        assert pa == pb
        for n in range(int(na), int(nb) + 1): out.add((pa, n))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('--lines'); ap.add_argument('--pin', default='')
    ap.add_argument('--restarts', type=int, default=8); ap.add_argument('--iters', type=int, default=40000)
    ap.add_argument('--nulls', action='store_true'); ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(); random.seed(a.seed)
    rows = read(a.file, parse_lines(a.lines) if a.lines else None)
    M = lm.load('fr-1530-despatches', order=5, spaces=False)
    alpha = M.alpha if isinstance(M.alpha, str) else ''.join(M.alpha)
    letters = [c for c in alpha if c.isalpha()]
    toks = [t for _, r in rows for t in r]
    syms = sorted({t for t in toks if not t.startswith('{')})
    ix = {s: i for i, s in enumerate(syms)}
    # segments: runs of cipher symbols separated by code words
    segs, cur, fixed = [], [], []
    for t in toks:
        if t.startswith('{'):
            segs.append(np.array(cur, dtype=np.int64)); cur = []
            fixed.append(CODE.get(t, ''))
        else:
            cur.append(ix[t])
    segs.append(np.array(cur, dtype=np.int64))
    fixed_enc = [M.encode(f) for f in fixed]
    L = np.array([M.index[c] for c in letters] + [-1])        # -1 = null
    choices = list(range(len(letters))) + ([len(letters)] if a.nulls else [])
    pins = {}
    for p in filter(None, a.pin.split(',')):
        s, c = p.split('='); pins[ix[s]] = letters.index(c)
    def plain_idx(k):
        lk = L[k]; parts = []
        for i, sg in enumerate(segs):
            v = lk[sg]; parts.append(v[v >= 0])
            if i < len(fixed_enc): parts.append(fixed_enc[i])
        return np.concatenate(parts)
    nnull = len(letters)
    def score(k):
        x = plain_idx(k)
        if not a.nulls: return M.score_idx(x)
        # with nulls, total log-probability rewards dropping text: score the mean per letter, scaled to the
        # cipher length, and allow at most 3 null signs
        if (k == nnull).sum() > 3 or len(x) < 20: return -1e9
        return M.score_idx(x) / len(x) * n
    def text(k): return ''.join(alpha[i] for i in plain_idx(k))
    freq = 'eaisnrtoulcdmp'
    n = sum(len(s) for s in segs)
    best = None
    for r in range(a.restarts):
        k = np.array([letters.index(random.choice(freq)) for _ in syms])
        for s, c in pins.items(): k[s] = c
        s = score(k); T = 2.0
        free = [i for i in range(len(syms)) if i not in pins]
        for it in range(a.iters):
            j = random.choice(free); old = k[j]; k[j] = random.choice(choices)
            s2 = score(k)
            if s2 >= s or random.random() < math.exp((s2 - s) / T): s = s2
            else: k[j] = old
            T = max(0.02, T * 0.99988)
        print(f'restart {r}: {s / n:.3f}  {text(k)[:150]}', flush=True)
        if best is None or s > best[0]: best = (s, k.copy())
    s, k = best
    print(f'\nBEST {s / n:.3f} per sign, {n} signs, {len(syms)} kinds')
    print(' '.join(f'{sym}={(letters + ["_"])[k[i]]}' for i, sym in enumerate(syms)))
    for key, r in rows:
        print(f'L{key[0]}.{key[1]:<3}', ''.join(CODE.get(t, '[' + t + ']') if t.startswith('{') else (letters + ['_'])[k[ix[t]]] for t in r))

if __name__ == '__main__':
    main()
