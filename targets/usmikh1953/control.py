#!/usr/bin/env python3
"""Statistical null controls and out-of-sample cross-validation for usmikh1953 (avr.org.ua 11129 + 11130).

Trains a smoothed Ukrainian character bigram language model strictly on the disjoint
clear-text Ukrainian prose of reading_11129.md and reading_11130.md (outside all ⟦...⟧
cipher passages), then runs 5,000 random permutations of the key's value multiset across:
  1. All letter-valued signs in the combined corpus (11129 + 11130),
  2. Strict repeat-only letter-valued signs (>=2 occurrences across 11129 + 11130),
  3. Blind out-of-sample transfer: signs appearing in 11130 evaluated strictly on 11129,
  4. Blind out-of-sample transfer: signs appearing in 11129 evaluated strictly on 11130.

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
    clear_parts = []
    for fn in ("reading_11129.md", "reading_11130.md"):
        with open(os.path.join(HERE, fn), encoding="utf-8") as fh:
            body = fh.read().split("## Notes")[0]
        lines = [l for l in body.splitlines() if not l.strip().startswith(("#", "<!--"))]
        clear_parts.append(re.sub(r"⟦[^⟧]*⟧", " ", "\n".join(lines)).lower())
    clear_only = "\n".join(clear_parts)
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


def load_segments(fn):
    segs = []
    with open(os.path.join(HERE, fn), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            segs.append(s.split("\t")[2].split())
    return segs


def extract_seqs(segs, allowed_set):
    seqs = []
    for seg in segs:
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
    segs29 = load_segments("transcription_11129.txt")
    segs30 = load_segments("transcription_11130.txt")
    segs_all = segs29 + segs30

    c29 = Counter(t for seg in segs29 for t in seg)
    c30 = Counter(t for seg in segs30 for t in seg)
    c_all = c29 + c30

    all_signs = sorted(key.keys())
    run_perm_test("all_valued", all_signs, key, extract_seqs(segs_all, set(all_signs)), bi_lp, seed=20261229)

    rep_signs = sorted(s for s in key if c_all[s] >= 2)
    run_perm_test("repeat_only_ge2", rep_signs, key, extract_seqs(segs_all, set(rep_signs)), bi_lp, seed=20261230)

    # Blind out-of-sample cross-validation: signs in 11130 evaluated on 11129
    s30_in_29 = sorted(s for s in key if c30[s] > 0 and c29[s] > 0)
    run_perm_test("crossval_11130_to_11129", s30_in_29, key, extract_seqs(segs29, set(s30_in_29)), bi_lp, seed=20261231)

    # Blind out-of-sample cross-validation: signs in 11129 evaluated on 11130
    run_perm_test("crossval_11129_to_11130", s30_in_29, key, extract_seqs(segs30, set(s30_in_29)), bi_lp, seed=20261232)

    print("CONTROL PASS")


if __name__ == "__main__":
    main()
