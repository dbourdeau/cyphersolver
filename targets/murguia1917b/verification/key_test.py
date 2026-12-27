"""Key test for a table of four shifted alphabets (numbers 1-26, 27-52, 53-78, 79-100; 00 = 100).

Repeats the figures of MEASURE.txt from the files in ../transcriptions.

Run:  python key_test.py quijote.txt [telegram]
  quijote.txt  Don Quijote, Project Gutenberg #2000, plain text UTF-8 (the same
               file is in the Zenodo record 10.5281/zenodo.25595075)
  telegram     the one used to look for the key (default: t3)
Needs numpy. Takes less than a minute.
"""
import re, sys, unicodedata
from pathlib import Path
import numpy as np

KEY, BIG = "UFOY", "t3"
AL = "abcdefghijlmn\u00f1opqrstuvxyz"          # 25 letters, k and w folded below
A = len(AL)
FOLD = np.array([AL.index({"k": "q", "w": "v"}.get(c, c)) for c in "abcdefghijklmnopqrstuvwxyz"])


def model(path):
    """Log probability of a letter after the three before it, smoothed with shorter sequences."""
    t = Path(path).read_text(encoding="utf-8").lower().replace("\u00f1", "#")
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not "\u0300" <= c <= "\u036f")
    t = re.sub("[^a-z\u00f1]", "", t.replace("#", "\u00f1")).translate({107: None, 119: None})
    n = np.array([AL.index(c) for c in t])
    code, count = n, [np.bincount(n, minlength=A).astype(float)]
    for k in (2, 3, 4):
        code = code[:-1] * A + n[k - 1:]
        count.append(np.bincount(code, minlength=A ** k).astype(float))
    p = (count[0] + 1) / (len(n) + A)
    for k in (1, 2, 3):
        shorter = np.tile(p, A if k > 1 else 1).reshape(-1, A)
        p = ((count[k].reshape(-1, A) + 5 * shorter) / (count[k - 1].reshape(-1, 1) + 5)).ravel()
    return np.log(p)


def windows(path):
    """All sequences of four numbers inside one run in cipher. Clear words and ? cut a run."""
    body = "".join(l for l in Path(path).read_text(encoding="utf-8").splitlines(True) if not l.startswith("#"))
    out = []
    for run in re.split(r"\[[^\]]*\]|\?", body):
        g = [int(x) or 100 for x in run.split()]
        out += [g[i:i + 4] for i in range(len(g) - 3)]
    return np.array(out, dtype=int).reshape(-1, 4) - 1


def score(w, key, lm, perm=None):
    w = w if perm is None else perm[w]
    x = FOLD[(w % 26 + np.asarray(key)[w // 26]) % 26]
    return lm[((x[:, 0] * A + x[:, 1]) * A + x[:, 2]) * A + x[:, 3]].mean()


def search(w, lm):
    """Every one of the 26^4 = 456,976 keys."""
    best = (-99.0, None)
    k2, k3 = [m.ravel() for m in np.meshgrid(range(26), range(26), indexing="ij")]
    row, col = w // 26, w % 26
    for a in range(26):
        for b in range(26):
            keys = np.stack([np.full(676, a), np.full(676, b), k2, k3])
            code = 0
            for j in range(4):
                code = code * A + FOLD[(col[:, j] + keys[row[:, j]].T) % 26]
            s = lm[code].mean(axis=1)
            i = int(s.argmax())
            if s[i] > best[0]:
                best = (float(s[i]), (a, b, int(k2[i]), int(k3[i])))
    return best


def name(key):
    return "".join(chr(65 + k) for k in key)


def main():
    lm = model(sys.argv[1])
    big = sys.argv[2] if len(sys.argv) > 2 else BIG
    files = sorted((Path(__file__).resolve().parent.parent / "transcriptions").glob("t*.txt"), key=lambda f: int(f.stem[1:]))
    w = {f.stem: windows(f) for f in files}
    key = [ord(c) - 65 for c in KEY]
    s, k = search(w[big], lm)
    print(f"all 456,976 keys on {big} alone ({len(w[big])} sequences): best {name(k)}, {s:.3f}")
    rest = np.concatenate([v for t, v in w.items() if t != big])
    print(f"the other telegrams with {name(k)}, nothing changed ({len(rest)} sequences): {score(rest, k, lm):.3f}")
    every = np.concatenate(list(w.values()))
    print(f"all with {KEY} ({len(every)} sequences): {score(every, key, lm):.3f}")
    rng = np.random.default_rng(1917)
    rnd = max(score(every, q, lm) for q in rng.integers(0, 26, (2000, 4)) if name(q) != KEY)
    shf = max(score(every, key, lm, rng.permutation(100)) for _ in range(2000))
    print(f"best of 2000 random keys: {rnd:.3f}; best of 2000 shuffled keys: {shf:.3f} (seed 1917)")
    r4 = sorted(((score(every, key[:3] + [d], lm), chr(65 + d)) for d in range(26)), reverse=True)[:4]
    print("fourth row, the other three fixed: " + ", ".join(f"{c} {v:.3f}" for v, c in r4))


main()
