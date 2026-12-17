"""Kain (Qaen) 1915: tool for a two-digit coordinate cipher (a Polybius-type grid with one coordinate 1-3),
read as a simple substitution of pairs by letters.

Pieces
- parse(digits): finds the orientation (which digit of a pair is the small 1-3 coordinate) and the single place where
  the parity breaks (an inserted or dropped digit), and returns the pair sequence. The first group is treated as an
  indicator and left out (option keep_first=False).
- LM: letter 4-gram log10 model from German (or French) prose, letters A-Z, umlauts as AE OE UE, sharp s as SS.
- solve(pairs): injective map pair -> letter; hill climbing on swaps with iterated perturbation, many restarts,
  score = sum of 4-gram log10 probabilities. Seeded, so reruns reproduce.

usage (library): see run_plants.py and run_target.py. Run Python with -I.
"""
import math, random, unicodedata, collections
import numpy as np

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SMALL = set("123")


def clean(text, lang="de"):
    t = text
    s, e = t.find("*** START"), t.find("*** END")
    if s > 0 and e > s:
        t = t[s:e]
    t = t.upper()
    if lang == "de":
        for a, b in (("Ä", "AE"), ("Ö", "OE"), ("Ü", "UE"), ("ß", "SS")):
            t = t.replace(a, b)
    t = unicodedata.normalize("NFKD", t)
    return "".join(c for c in t if c in A)


def build_lm(paths, lang="de"):
    txt = "".join(clean(open(p, encoding="utf-8", errors="ignore").read(), lang) for p in paths)
    arr = np.frombuffer(txt.encode(), dtype=np.uint8).astype(np.int64) - 65
    idx = ((arr[:-3] * 26 + arr[1:-2]) * 26 + arr[2:-1]) * 26 + arr[3:]
    cnt = np.bincount(idx, minlength=26 ** 4).astype(np.float64)
    tot = cnt.sum()
    lm = np.where(cnt > 0, np.log10(np.maximum(cnt, 1) / tot), math.log10(0.01 / tot))
    return lm.astype(np.float64), len(txt)


def parse(digits, keep_first=False):
    """Return (pairs, info). Pairs are 2-char strings with the small (1-3) coordinate first, whatever the order on
    the page. Tries both orientations, start offset 0 or 1, and at most one digit removed anywhere (a telegraph
    garble); keeps the parse with fewest digits outside 1-3 in the small slot (ties: no removal, then offset 0)."""
    s = digits if keep_first else digits[5:]
    n = len(s)
    best = None
    for small_first in (True, False):
        for p in (0, 1):
            for d in [None] + list(range(n)):
                t = s if d is None else s[:d] + s[d + 1:]
                prs = [t[i:i + 2] for i in range(p, len(t) - 1, 2)]
                v = sum(1 for x in prs if (x[0] if small_first else x[1]) not in SMALL)
                cost = (v, d is not None, p)
                if best is None or cost < best[0]:
                    best = (cost, small_first, p, d, prs)
    (v, _, _), sf, p, d, prs = best
    pairs = [x if sf else x[1] + x[0] for x in prs]
    return pairs, dict(small_first=sf, start=p, removed_digit_at=d, violations=v)


class Solver:
    def __init__(self, lm):
        self.lm = lm

    def score_idx(self, t):
        return float(self.lm[((t[:-3] * 26 + t[1:-2]) * 26 + t[2:-1]) * 26 + t[3:]].sum())

    def solve(self, pairs, seed=0, restarts=60, perturb_rounds=40):
        syms = sorted(set(pairs))
        sidx = {s: i for i, s in enumerate(syms)}
        ct = np.array([sidx[p] for p in pairs], dtype=np.int64)
        m = len(syms)
        rnd = random.Random(seed)
        best_all = (-1e18, None)
        # start from frequency order (German letter order) once, then random keys
        freq_de = list("ENISRATDHULCGMOBWFKZPVJYXQ")
        order = [s for s, _ in collections.Counter(pairs).most_common()]
        K = max(26, m)
        pool = list(range(26)) + [4] * (K - 26)  # more symbols than letters: extra copies of E
        for r in range(restarts):
            if r == 0:
                key, left = [], list(pool)
                for s in syms:
                    L = A.index(freq_de[order.index(s)]) if order.index(s) < 26 else None
                    if L is None or L not in left:
                        L = left[0]
                    key.append(L); left.remove(L)
                key = key + left
            else:
                key = list(pool)
                rnd.shuffle(key)
            key = np.array(key, dtype=np.int64)
            cur = self.score_idx(key[ct])
            best_r = (cur, key.copy())
            for pr in range(perturb_rounds):
                improved = True
                while improved:
                    improved = False
                    for i in range(m):
                        for j in range(i + 1, K):
                            key[i], key[j] = key[j], key[i]
                            sc = self.score_idx(key[ct])
                            if sc > cur + 1e-9:
                                cur = sc
                                improved = True
                            else:
                                key[i], key[j] = key[j], key[i]
                if cur > best_r[0]:
                    best_r = (cur, key.copy())
                # perturb: 2-4 random swaps from the round best
                key = best_r[1].copy()
                for _ in range(rnd.randint(2, 4)):
                    i = rnd.randrange(m)
                    j = rnd.randrange(K)
                    key[i], key[j] = key[j], key[i]
                cur = self.score_idx(key[ct])
            if best_r[0] > best_all[0]:
                best_all = best_r
        sc, key = best_all
        text = "".join(A[key[sidx[p]]] for p in pairs)
        mapping = {s: A[key[sidx[s]]] for s in syms}
        return sc, text, mapping
