"""Reproduce the four exploratory paragraph B shuffle tests (Codex and Claude).
Uses Brackx's printed first values, before local readings. No external downloads.
"""
import collections
import hashlib
import math
import random
import re
import statistics
import unicodedata
import replay

N = 9999
corpus = replay.text("../chauran1662/tests/spanish_reference_corpus.txt")
assert hashlib.sha256(corpus.encode()).hexdigest() == "826762a99f6bce30462e1a31748245c3f3c4f630fa82d2db3f1127c36e00f698"
key = {k: r['literal'] for k,r in replay.KEY.items()}
rows = [(r['line'], r['ordinal'], r['shape'], r['key_855'], r['alignment'])
        for r in replay.rows("transcription/m1563_signs.tsv")]


def letters(s):
    return re.sub("[^a-z]", "", unicodedata.normalize("NFD", s.lower()))


ref = letters(corpus)
tri = collections.Counter(ref[i:i + 3] for i in range(len(ref) - 2))
weight = {t: math.log1p(n) for t, n in tri.items()}
prompts = ["ιos", "o-ọ", "□", "A h v", "8ſ o3 Ạ", "tt o3 □", "T e", "tt 6"]
strict = prompts + ["∃ h -g -8 ∇ q ιos"]


def signs(block, mask, secure):
    seq = [r for r in rows if r[0].startswith(block) and r[2] not in (".", ",")]
    gs = [unicodedata.normalize("NFC", r[2].rstrip("?")) for r in seq]
    omit = set()
    for phrase in mask:
        words = unicodedata.normalize("NFC", phrase).split()
        for i in range(len(seq) - len(words) + 1):
            if gs[i:i + len(words)] == words:
                omit.update(range(i, i + len(words)))
    return [None if i in omit or r[3] in ("-", "?") or (secure and r[4] != "match")
            else r[3] for i, r in enumerate(seq)]

out = ["| Passage and null | Units kept | Trigrams | Observed | Null median | Null 95th | At least observed | p+ |",
       "|---|---:|---:|---:|---:|---:|---:|---:|"]

def test(block, name, mask=(), secure=False, vowel=False, band=False):
    seq = signs(block, mask, secure)
    vals = {k: letters(key[k].split("/")[0]) for k in sorted(set(seq) - {None})}
    freq = collections.Counter(k for k in seq if k)
    pools = collections.defaultdict(list)
    for k, v in vals.items():
        cls = "code" if k == "ιos" else "word" if v in ("que", "no", "yo") else "phonetic"
        extra = ""
        if vowel and cls == "phonetic":
            extra = ("V" if v in "aeiouy" else "C") if len(v) == 1 else v[-1]
        b = ""
        if band:
            b = "1" if freq[k] == 1 else "2-3" if freq[k] <= 3 else "4+"
        pools[(len(v), cls, extra, b)].append(k)
    windows, buf = [], []
    for j, k in enumerate(seq):
        if k is None:
            buf.clear()
            continue
        for off in range(len(vals[k])):
            buf.append((j, k, off))
            if len(buf) >= 3 and buf[-3][0] != j:
                windows.append(tuple((t[1], t[2]) for t in buf[-3:]))
    if not windows:
        out.append(f"| {block}, {name} | 0 | 0 | - | - | - | - | - |")
        return
    def score(v):
        return sum(weight.get(v[a][i] + v[b][j] + v[c][l], 0.) for (a, i), (b, j), (c, l) in windows) / len(windows)
    rng = random.Random(1563)
    true = score(vals)
    dist = []
    for _ in range(N):
        sh = {}
        for ks in pools.values():
            vs = [vals[k] for k in ks]
            rng.shuffle(vs)
            sh.update(zip(ks, vs))
        dist.append(score(sh))
    dist.sort()
    hits = sum(v >= true for v in dist)
    fixed = sum(1 for ks in pools.values() if len(ks) == 1)
    kept = sum(k is not None for k in seq)
    out.append(f"| {block}, {name} (pools {len(pools)}, singleton pools {fixed}) | {kept} | {len(windows)} | {true:.4f} | "
               f"{statistics.median(dist):.4f} | {dist[int(.95 * N)]:.4f} | {hits} | {(hits + 1) / (N + 1):.4f} |")

test("B", "strict, Codex null (replay)", strict, True)
test("B", "strict, vowel classes", strict, True, vowel=True)
test("B", "strict, frequency bands", strict, True, band=True)
test("B", "strict, vowel classes and frequency bands", strict, True, vowel=True, band=True)
print("\n".join(out))
