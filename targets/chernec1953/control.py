#!/usr/bin/env python3
"""Statistical null controls and split-half blind cross-validation for chernec1953 (avr.org.ua 11128).

Trains a smoothed Ukrainian character bigram language model strictly on the disjoint
clear-text Ukrainian prose of reading.md (outside all ⟦...⟧ cipher passages), then runs
5,000 random permutations of the key's value multiset across:
  1. All valued signs (133 signs; every valued sign occurs >=2 times),
  2. Strict repeat-only signs (>=2 occurrences; identical to all_valued since zero singletons are valued),
  3. High-frequency signs (>=3 occurrences),
  4. Split-half blind cross-validation: signs appearing in pp. 1-7 evaluated strictly on pp. 8-11,
  5. Split-half blind cross-validation: signs appearing in pp. 8-11 evaluated strictly on pp. 1-7.

Exits 0 on pass.
"""
import math
import os
import random
import re
import statistics
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
ALPH_SET = set(ALPH)


def build_disjoint_lm():
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        body = fh.read().split("## Notes")[0]
    lines = [l for l in body.splitlines() if not l.strip().startswith(("#", "<!--"))]
    clear_only = re.sub(r"⟦[^⟧]*⟧", " ", "\n".join(lines)).lower()
    words = [
        w.replace("ґ", "г")
        for w in re.findall(r"[абвгґдеєжзиіїйклмнопрстуфхцчшщюяь]+", clear_only)
        if len(w) >= 2
    ]
    uni = Counter()
    bi = Counter()
    for w in words:
        for i, ch in enumerate(w):
            uni[ch] += 1
            if i + 1 < len(w):
                bi[w[i : i + 2]] += 1
    v = len(ALPH)
    bi_lp = {}
    for a in ALPH:
        denom = uni[a] + 0.5 * v
        for b in ALPH:
            bi_lp[a + b] = math.log((bi[a + b] + 0.5) / denom)
    return bi_lp, len(words), sum(len(w) for w in words)


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            sign, val = s.split("\t")[:2]
            if val in ALPH_SET:
                key[sign] = val
    return key


def load_segments():
    segs = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, pg, toks_s = s.split("\t")
            segs.append((sid, int(pg[1:]), toks_s.split()))
    return segs


def extract_seqs(segs, allowed_set):
    seqs = []
    for _, _, seg in segs:
        cur = []
        for t in seg:
            if t in allowed_set:
                cur.append(t)
            else:
                if len(cur) >= 2:
                    seqs.append(cur)
                cur = []
        if len(cur) >= 2:
            seqs.append(cur)
    return seqs


def score_seqs(seqs, mp, bi_lp):
    tot = 0.0
    n = 0
    for seq in seqs:
        dec = [mp[t] for t in seq]
        for i in range(len(dec) - 1):
            tot += bi_lp[dec[i] + dec[i + 1]]
            n += 1
    return tot / n


def run_perm_test(name, signs, key, seqs, bi_lp, seed):
    vals = [key[s] for s in signs]
    true_sc = score_seqs(seqs, key, bi_lp)
    rng = random.Random(seed)
    nulls = []
    for _ in range(5000):
        shuf = vals[:]
        rng.shuffle(shuf)
        nulls.append(score_seqs(seqs, dict(zip(signs, shuf)), bi_lp))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (true_sc - mu) / sd
    n_ge = sum(1 for x in nulls if x >= true_sc)
    p_emp = (n_ge + 1) / (len(nulls) + 1)
    n_toks = sum(len(s) for s in seqs)
    print(
        f"[{name}] signs={len(signs)} toks={n_toks} true={true_sc:.4f} "
        f"null_mean={mu:.4f} sd={sd:.4f} z={z:.2f} p={p_emp:.6f} exceedances={n_ge}/5000"
    )
    assert z > 10.0 and n_ge == 0, f"{name} failed: z={z:.2f}, exceedances={n_ge}"


def main():
    bi_lp, n_words, n_chars = build_disjoint_lm()
    print(f"Disjoint clear-text Ukrainian LM: {n_words} words, {n_chars} letters")
    key = load_key()
    segs = load_segments()
    c_all = Counter(t for _, _, toks in segs for t in toks)

    all_signs = sorted(key.keys())
    run_perm_test("all_valued", all_signs, key, extract_seqs(segs, set(all_signs)), bi_lp, seed=20261229)

    rep2 = sorted(s for s in key if c_all[s] >= 2)
    run_perm_test("repeat_only_ge2", rep2, key, extract_seqs(segs, set(rep2)), bi_lp, seed=20261230)

    rep3 = sorted(s for s in key if c_all[s] >= 3)
    run_perm_test("repeat_only_ge3", rep3, key, extract_seqs(segs, set(rep3)), bi_lp, seed=20261231)

    segs_h1 = [s for s in segs if s[1] <= 7]
    segs_h2 = [s for s in segs if s[1] >= 8]
    c_h1 = Counter(t for _, _, toks in segs_h1 for t in toks)
    c_h2 = Counter(t for _, _, toks in segs_h2 for t in toks)
    shared = sorted(s for s in key if c_h1[s] > 0 and c_h2[s] > 0)
    run_perm_test("split_p1_7_to_p8_11", shared, key, extract_seqs(segs_h2, set(shared)), bi_lp, seed=20261232)
    run_perm_test("split_p8_11_to_p1_7", shared, key, extract_seqs(segs_h1, set(shared)), bi_lp, seed=20261233)

    print("CONTROL PASS")


if __name__ == "__main__":
    main()
