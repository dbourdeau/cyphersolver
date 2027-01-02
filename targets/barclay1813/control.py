"""Control: the word entries of key.tsv dealt to the numbers at random, 2,000 times (letters and working signs stay).
Two scores: cipher words without a value (a working sign asks for a word form that the entry does not have), and the mean
log probability of each word pair in period prose. Arguments: text files of period prose (control_output.txt names ours)."""
import collections
import math
import random
import re
import sys
import replay

txt = " ".join(re.sub(r"[^a-z ]", " ", re.sub(r"-\s+", "", open(p, errors="ignore").read().lower())) for p in sys.argv[1:]).split()
U, B, N = collections.Counter(txt), collections.Counter(zip(txt, txt[1:])), len(txt)
real = replay.key()

def score(k):
    replay.key = lambda: k
    w = ["".join("#" if v is None else v for _, v in x) for x in replay.mechanical()[0][1]]
    s = sum(math.log((B[a, c] + 0.4 * (U[c] + 0.1) / N) / (U[a] + 0.4)) for a, c in zip(w, w[1:]))
    return sum("#" in x for x in w), s / (len(w) - 1)

r = score(real)
ks = [n for n, f in real.items() if int(n) > 25 and not f[0].startswith("(")]
random.seed(1813)
res = []
for _ in range(2000):
    v = [real[n] for n in ks]
    random.shuffle(v)
    res.append(score({**real, **dict(zip(ks, v))}))
print(f"period prose: {N} words")
print(f"code book: {r[0]} cipher word without a value, mean log p {r[1]:.2f}")
print(f"2000 deals: fewest without a value {min(x[0] for x in res)}, mean {sum(x[0] for x in res)/2000:.1f}; best log p {max(x[1] for x in res):.2f}, mean {sum(x[1] for x in res)/2000:.2f}")
