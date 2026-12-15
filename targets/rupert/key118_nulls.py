"""Relabel entire letter classes, independently scoring each printed passage.

Run python targets/rupert/key118_nulls.py DIR with the Internet Archive
Warburton OCRs from https://archive.org/download/ID/ID_djvu.txt saved
as DIR/ID.txt. See the identifiers and byte hashes below. No fitting.
"""
import collections
import hashlib
import math
from pathlib import Path
import random
import re
import sys

from keys import K118_LET
from replay import mechanical

alphabet = sorted(set(K118_LET.values()))
corpus = {
    "memoirsofprincer01warbuoft.txt": "1f72ee9458f96f5554654b8bb58e5ca32b4ac2c0fa9800a9dc3a0f75e1bbd8e1",
    "memoirsofprincer02warbuoft.txt": "2176527af2d99aeb556cb45a9671c7d4cc81126614993d1de7b90f9b34d18801",
    "memoirsofprincer03warbuoft.txt": "f2439aac87f54cef11910a35500f6e7dba9f0f7f1ec925e9d4816d8bc199da1d",
}
parts = []
for name, digest in corpus.items():
    path = Path(sys.argv[1]) / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"OCR differs from the one scored: {name}")
    parts.append(path.read_text(encoding="utf-8", errors="replace").lower())
words = re.findall("[a-z]+", "".join(parts).replace("u", "v").replace("j", "i"))
freq = collections.Counter(words)
stream = "".join(words)
uni = collections.Counter(stream)
bi = collections.Counter(zip(stream, stream[1:]))
logp = {(a, b): math.log((bi[a, b] + 0.5) / (uni[a] + len(alphabet) / 2))
        for a in alphabet for b in alphabet}


def coverage(s):
    # Work backwards, allowing gaps and recording the winning segmentation.
    best = [(0, ()) for _ in range(len(s) + 1)]
    for i in reversed(range(len(s))):
        best[i] = best[i+1]
        for j in range(i+3, min(len(s), i+15)+1):
            if freq[s[i:j]] >= 3:
                best[i] = max(best[i], (j-i+best[j][0], (s[i:j],)+best[j][1]))
    return best[0]


def measure(runs):
    pairs = [p for run in runs for p in zip(run, run[1:])]
    return sum(logp[p] for p in pairs)/len(pairs), sum(coverage(run)[0] for run in runs)


rng = random.Random(20261215)
draws = 20000
for doc, (units,) in mechanical():
    # Both word codes and open codes break a run. Nulls do not.
    runs = "".join(v if v is not None and len(v) <= 1 else " " for _, v in units).split()
    print(doc, [(r, coverage(r)) for r in runs])
    score, n = measure(runs)
    a = b = 0
    for _ in range(draws):
        shuffled = alphabet.copy()
        rng.shuffle(shuffled)
        table = str.maketrans(dict(zip(alphabet, shuffled)))
        s, c = measure([r.translate(table) for r in runs])
        a += s >= score
        b += c >= n
    print("score, coverage", round(score, 4), n, "null >= (bigram, dictionary)", a, b,
          "of", draws, "p+1", (a+1)/(draws+1), (b+1)/(draws+1))
