"""Key test for a table of four shifted alphabets (numbers 1-26, 27-52, 53-78, 79-100; 00 = 100).

A row marked ? in KEY has no number in the texts and is left out of the search.
Repeats the figures of MEASURE.txt from the files in ../transcriptions.

Run:  python key_test.py quijote.txt
  quijote.txt  Don Quijote, Project Gutenberg #2000, plain text UTF-8 (the same
               file is in the Zenodo record 10.5281/zenodo.25595075)
Only t1 to t3, which use the numbers 01 to 52. t4 to t6, added on 2 January 2027, give the
other two rows (A, V) and are not in this test.
Needs numpy. Takes less than a minute.
"""
import itertools, re, sys, unicodedata
from pathlib import Path
import numpy as np

KEY = "SZ??"
ROWS = len(KEY.rstrip("?"))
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
    """Every key over the rows in use (26^ROWS)."""
    best = (-99.0, None)
    for key in itertools.product(range(26), repeat=ROWS):
        s = score(w, key, lm)
        if s > best[0]:
            best = (float(s), key)
    return best


def name(key):
    return "".join(chr(65 + k) for k in key)


def main():
    lm = model(sys.argv[1])
    files = sorted((Path(__file__).resolve().parent.parent / "transcriptions").glob("t[1-3].txt"), key=lambda f: int(f.stem[1:]))
    w = {f.stem: windows(f) for f in files}
    key = [ord(c) - 65 for c in KEY[:ROWS]]
    assert all(v.max() < 26 * ROWS for v in w.values() if len(v))
    for t, v in w.items():
        s, k = search(v, lm)
        print(f"all {26 ** ROWS} keys on {t} alone ({len(v)} sequences): best {name(k)}, {s:.3f}")
    every = np.concatenate(list(w.values()))
    print(f"all with {name(key)} ({len(every)} sequences): {score(every, key, lm):.3f}")
    rng = np.random.default_rng(1917)
    ranked = sorted(((score(every, q, lm), name(q)) for q in itertools.product(range(26), repeat=ROWS)), reverse=True)
    print(f"second best key: {ranked[1][1]}, {ranked[1][0]:.3f}")
    n = 26 * ROWS
    shf = max(score(every, key, lm, rng.permutation(n)) for _ in range(2000))
    print(f"best of 2000 shuffled keys: {shf:.3f} (seed 1917)")


main()
