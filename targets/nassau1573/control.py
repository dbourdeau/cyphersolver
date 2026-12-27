"""Control for nassau1573 (WVO 5549 pp. 1-3, Key A / verendertte Ciffer):
Does Key A's output read as German because of the recovered 5x5 column-transposed key, or would a random key do?

Scoring:
- Cipher-only segments (split at cleartext `{...}` boundaries and open nomenclator codes, with nulls dropped).
- Score = letters covered by German words of 4+ letters from the repository lexicon
  (`lang/lexicons/de.json.gz`, modern German — Early New High German spellings are often missed,
  so this score is a conservative lower bound), using optimal non-overlapping DP cover per segment.
- Two independent 2,000-trial Monte Carlo controls (fixed seed 5549):
  1. Sign-level shuffle: same valued alphabetic signs (`1-124` excluding nulls), values shuffled freely.
  2. Block-preserving shuffle: preserves the exact 5x5 step-+5 homophone equivalence classes (24 letters)
     and shuffles only the 24 letter labels across the 24 homophone classes.
- Also reports the mod-5 periodicity chi-square test on alphabetic token counts in `1-124`.

Run from the repository root:
    python3 targets/nassau1573/control.py
"""
import gzip
import importlib.util
import json
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FOLD = str.maketrans({'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 's', 'v': 'u', 'j': 'i', 'y': 'i'})
LEX = {
    w.lower().translate(FOLD)
    for w in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'de.json.gz')))
    if len(w) >= 4
}
MAXW = 16

spec = importlib.util.spec_from_file_location('rp', os.path.join(HERE, 'replay.py'))
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

KEY = {s: v for s, v in rp.key().items() if v and v != '-' and len(v) == 1}
VALUED = sorted(KEY.keys(), key=lambda x: int(x))

# Build cipher-only alphabetic token segments (1-124), split at cleartext `{...}` and nomenclator codes (>=140)
SEGMENTS = []
cur = []
for _d, _lab, tok, val in rp.tokens():
    if val is None or val == '?' or len(val) > 1:
        if cur:
            SEGMENTS.append(cur)
            cur = []
    elif val == '':
        continue  # null
    else:
        cur.append(tok)
if cur:
    SEGMENTS.append(cur)


def cover(s):
    best = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1):
        best[i] = best[i - 1]
        for L in range(4, min(MAXW, i) + 1):
            if s[i - L:i] in LEX:
                best[i] = max(best[i], best[i - L] + L)
    return best[-1]


def score(k):
    tot = n = 0
    for seg in SEGMENTS:
        s = ''.join(k.get(u, '#') for u in seg).translate(FOLD)
        tot += cover(s)
        n += len(s)
    return tot, n


def stats(xs, real):
    mean = sum(xs) / len(xs)
    sd = math.sqrt(sum((x - mean) ** 2 for x in xs) / len(xs))
    z = (real - mean) / sd if sd > 0 else float('inf')
    ge = sum(x >= real for x in xs)
    return mean, sd, max(xs), z, ge


# 1. Mod-5 periodicity check across 5x5 blocks in 1-124 (excluding null column {9,14,19,24})
block_mod_counts = [[0] * 5 for _ in range(5)]
for seg in SEGMENTS:
    for tok in seg:
        num = int(tok)
        if 1 <= num <= 124:
            if num <= 24:
                b, col = 0, (num - 1) % 5 if num <= 4 else (num) % 5
            else:
                b, col = (num - 25) // 25 + 1, (num - 25) % 5
            block_mod_counts[b][col] += 1

# Chi-square of non-uniformity across the 5 columns within each block (df = 4 per block, total df = 19)
chi2 = 0.0
for b, cols in enumerate(block_mod_counts):
    active = cols[:4] if b == 0 else cols
    tot_b = sum(active)
    exp = tot_b / len(active)
    if exp > 0:
        chi2 += sum((c - exp) ** 2 / exp for c in active)

# 2. Lexicon cover score for real Key A
real, n = score(KEY)

# 3. Sign-level shuffle control (2,000 trials)
rng = random.Random(5549)
vals = [KEY[s] for s in VALUED]
null_sign = []
for _ in range(2000):
    rng.shuffle(vals)
    null_sign.append(score(dict(zip(VALUED, vals)))[0])

# 4. Block-preserving homophone-class shuffle control (2,000 trials)
classes = {}
for s in VALUED:
    classes.setdefault(KEY[s], []).append(s)
letters = sorted(classes.keys())
null_block = []
for _ in range(2000):
    perm = letters[:]
    rng.shuffle(perm)
    k_perm = {}
    for orig_l, new_l in zip(letters, perm):
        for s in classes[orig_l]:
            k_perm[s] = new_l
    null_block.append(score(k_perm)[0])

m1, sd1, mx1, z1, ge1 = stats(null_sign, real)
m2, sd2, mx2, z2, ge2 = stats(null_block, real)

lines = [
    f"cipher segments: {len(SEGMENTS)}, alphabetic tokens: {n}",
    f"mod-5 column chi-square across 5 blocks (1-124): chi2 = {chi2:.1f}",
    f"real Key A: {real}/{n} ({100*real/n:.1f}%) letters covered by German words of 4+ letters",
    f"2000 sign-shuffled keys:  mean {m1:.1f} (sd {sd1:.1f}), max {mx1}, z = +{z1:.2f} sigma, at or above real: {ge1}/2000",
    f"2000 block-shuffled keys: mean {m2:.1f} (sd {sd2:.1f}), max {mx2}, z = +{z2:.2f} sigma, at or above real: {ge2}/2000",
]
print('\n'.join(lines))
