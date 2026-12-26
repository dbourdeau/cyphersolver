"""Test of the table in ../key.tsv on the texts in ../transcriptions.

Run:  python key_test.py quijote.txt
  quijote.txt  Don Quijote, Project Gutenberg #2000, plain text UTF-8 (the same
               file is in the Zenodo record 10.5281/zenodo.25595075)
Scores the decryption with Spanish letter sequences, for the key as it is and for
2000 copies of it with the letters shuffled among the numbers in use. Whole words
keep their place, because a word is Spanish wherever it stands. Needs numpy.
"""
import re, sys, unicodedata
from pathlib import Path
import numpy as np

AL = "abcdefghijlmn\u00f1opqrstuvxyz"
A = len(AL)


def clean(t):
    t = unicodedata.normalize("NFD", t.lower().replace("\u00f1", "#"))
    t = "".join(c for c in t if not "\u0300" <= c <= "\u036f")
    return re.sub("[^a-z\u00f1]", "", t.replace("#", "\u00f1")).replace("k", "").replace("w", "")


def model(path):
    n = np.array([AL.index(c) for c in clean(Path(path).read_text(encoding="utf-8"))])
    code, count = n, [np.bincount(n, minlength=A).astype(float)]
    for k in (2, 3, 4):
        code = code[:-1] * A + n[k - 1:]
        count.append(np.bincount(code, minlength=A ** k).astype(float))
    p = (count[0] + 1) / (len(n) + A)
    for k in (1, 2, 3):
        shorter = np.tile(p, A if k > 1 else 1).reshape(-1, A)
        p = ((count[k].reshape(-1, A) + 5 * shorter) / (count[k - 1].reshape(-1, 1) + 5)).ravel()
    return np.log(p).tolist()


def score(runs, key, lm):
    s = n = 0
    for run in runs:
        for part in run:
            x = [AL.index(c) for g in part for c in key[g]]
            for i in range(3, len(x)):
                s += lm[((x[i - 3] * A + x[i - 2]) * A + x[i - 1]) * A + x[i]]
                n += 1
    return s / n, n


def main():
    here = Path(__file__).resolve().parent.parent
    key = {}
    for line in (here / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        f = line.split("\t")
        key[int(f[0])] = clean(f[1])
    runs = []
    for p in sorted((here / "transcriptions").glob("t*.txt")):
        body = "".join(l for l in p.read_text(encoding="utf-8").splitlines(True) if not l.startswith("#"))
        for run in re.split(r"\[[^\]]*\]|\?", body):
            part, parts = [], []
            for g in map(int, run.split()):
                if g in key:
                    part.append(g)
                else:
                    parts.append(part)
                    part = []
            runs.append(parts + [part])
    used = sorted({g for r in runs for part in r for g in part})
    small = [g for g in used if len(key[g]) < 3]
    lm = model(sys.argv[1])
    s, n = score(runs, key, lm)
    print(f"the key as it is ({n} sequences, {len(used)} numbers in use): {s:.3f}")
    rng = np.random.default_rng(1917)
    best = -99.0
    for _ in range(2000):
        q = rng.permutation(len(small))
        best = max(best, score(runs, {**key, **{u: key[small[j]] for u, j in zip(small, q)}}, lm)[0])
    print(f"best of 2000 copies with the letters shuffled: {best:.3f} (seed 1917)")


main()
