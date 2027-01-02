"""Recover the key from the signs alone, and run the same search on shuffled signs.

    python derive_key.py            20 starts on the card, then 20 shuffled texts with 20 starts each; writes work/derive.out
    python derive_key.py --check    the card only; exit 1 unless the best key equals key.tsv in every value but F and K

Simulated annealing over one-to-one keys, scored with the repository's German letter model (lang/lm.py, de-modern, order 4, no spaces).
It uses no word division, no address and no value from the margin. Signs marked ? break the text. ä and ü stand as a and u in the
model, so the two signs with dots are left out of the search; they occur once each.
F (twice) and K (three times) come out as k and p here. Their values f and k come from the words of the card: für, Freude, Karten, Djoko."""
import pathlib
import random
import sys

import numpy as np

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
sys.path.insert(0, str(H.parent.parent))
import decode
from lang import lm

M = lm.load("de-modern", order=4, spaces=False)
A = "abcdefghijklmnopqrstuvwxyz"
IDX = M.encode(A)
TABLE = M.lp.reshape((M.A,) * 4)
DROP = {"?", "A2", "V2"}


def segments():
    out, cur = [], []
    for w in decode.words():
        for s in w:
            if s in DROP:
                out.append(cur)
                cur = []
            else:
                cur.append(s)
    return [s for s in out + [cur] if len(s) > 3]


def windows(segs, names):
    at = {s: i for i, s in enumerate(names)}
    return np.array([[at[s] for s in g[i:i + 4]] for g in segs for i in range(len(g) - 3)])


def score(win, key):
    k = IDX[key[win]]
    return float(TABLE[k[:, 0], k[:, 1], k[:, 2], k[:, 3]].mean())


def anneal(win, n, rng, steps=40000):
    key = np.array(rng.sample(range(26), 26))
    cur = best = score(win, key)
    top = key.copy()
    for i in range(steps):
        a, b = rng.randrange(n), rng.randrange(26)
        if a == b:
            continue
        key[[a, b]] = key[[b, a]]
        new = score(win, key)
        if new >= cur or rng.random() < np.exp((new - cur) / (0.12 * 0.02 ** (i / steps))):
            cur = new
            if cur > best:
                best, top = cur, key.copy()
        else:
            key[[a, b]] = key[[b, a]]
    return best, top


def search(segs, names, seed, starts=20):
    win, rng = windows(segs, names), random.Random(seed)
    return sorted((anneal(win, len(names), rng) for _ in range(starts)), key=lambda r: -r[0])


if __name__ == "__main__":
    segs = segments()
    names = sorted({s for g in segs for s in g})
    runs = search(segs, names, 1)
    found = {s: A[runs[0][1][i]] for i, s in enumerate(names)}
    wrong = {s: (v, decode.KEY[s]) for s, v in found.items() if decode.KEY[s] != v}
    same = sum(all(A[k[i]] == found[s] for i, s in enumerate(names)) for _, k in runs)
    lines = [f"card: {sum(map(len, segs))} signs, {len(names)} different; best {runs[0][0]:.4f}; {same} of {len(runs)} starts end in that key",
             "values that differ from key.tsv (search, key.tsv): " + (str(wrong) if wrong else "none")]
    if "--check" not in sys.argv:
        flat, res = [s for g in segs for s in g], []
        for k in range(20):
            g = flat[:]
            random.Random(100 + k).shuffle(g)
            it = iter(g)
            res.append(search([[next(it) for _ in s] for s in segs], names, 200 + k)[0][0])
        lines.append(f"20 shuffled texts, best of 20 starts each: mean {np.mean(res):.4f}, sd {np.std(res):.4f}, highest {max(res):.4f}")
        (H / "work" / "derive.out").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    sys.exit("--check" in sys.argv and not set(wrong) <= {"F", "K"})
