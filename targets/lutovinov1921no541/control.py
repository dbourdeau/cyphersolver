#!/usr/bin/env python3
"""5,000-trial statistical controls for lutovinov1921no541 (Catalogue #11249).

Evaluates the unchanged 29-letter 5x6 core block of Harumi-Matsuba's krassin1921 table
(excluding the extended entries 91=ц, 77=раб, 28=комисс so only the 29 core single-letter
dinomes are tested) on the 33 x 33 = 1,089-digit square of Radiogram Nr 541 against a
strictly disjoint historical Russian Cyrillic reference corpus (all Cyrillic passages in
targets/*/NOTES.md excluding lutovinov1921no541, krassin1921, stomoniakov1921, and kopp1921):

  1. Table-shuffle control (5,000 random permutations of the 29 core letter assignments,
     holding the 33 x 33 Nr 523 mirror layout fixed).
  2. Column-permutation control (5,000 random permutations of the 33 square columns,
     holding the 29-letter core table fixed).
"""
import collections
import glob
import json
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ALPHA = "абвгдежзиклмнопрстуфхцчшщыьэюя"
EXCLUDED_TARGETS = {"lutovinov1921no541", "krassin1921", "stomoniakov1921", "kopp1921"}


def load_disjoint_russian_3gram():
    words = []
    for path in sorted(glob.glob(os.path.join(REPO, "targets", "*", "NOTES.md"))):
        slug = os.path.basename(os.path.dirname(path))
        if slug in EXCLUDED_TARGETS:
            continue
        with open(path, encoding="utf-8", errors="ignore") as fh:
            txt = fh.read()
        for w in re.findall(r"[а-яА-ЯёЁ]{2,}", txt):
            words.append(w.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь"))
    corpus = "".join(ch for w in words for ch in w if ch in ALPHA)
    if len(corpus) < 5000:
        raise RuntimeError(f"Disjoint Russian corpus too small ({len(corpus)} chars)")
    c3 = collections.Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    c2 = collections.Counter(corpus[i : i + 2] for i in range(len(corpus) - 2))
    return len(words), len(corpus), c3, c2


def score_3gram(text, c3, c2):
    v = len(ALPHA)
    letters = [ch for ch in text if ch in ALPHA]
    if len(letters) < 3:
        return -10.0
    st = "".join(letters)
    tot = 0.0
    for i in range(len(st) - 2):
        tot += math.log((c3[st[i : i + 3]] + 0.05) / (c2[st[i : i + 2]] + 0.05 * v))
    return tot / (len(st) - 2)


def load_square_digits():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    groups = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            groups.extend(s.split())
    trim_idx = meta["framing"]["trim_leading_digit_group_index"]
    drop_set = set(meta["framing"]["drop_duplicate_burst_group_indices"])
    n = meta["grid_rows"]
    eff = [g[1:] if i == trim_idx else g for i, g in enumerate(groups) if i not in drop_set]
    return "".join(eff)[: n * n], n


def load_core_28_key():
    core = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if not parts or parts[0] == "pair":
                continue
            pair, val = parts[0].strip(), parts[1].strip()
            note = parts[2] if len(parts) > 2 else ""
            if len(val) == 1 and val in ALPHA and ("5x6 core block" in note or "outside the 5x6 block" in note):
                core[pair] = val
    return core


def pairs_from_col_order(digits, n, col_order):
    cols = [digits[c * n : (c + 1) * n] for c in col_order]
    row_str = "".join("".join(cols[c][r] for c in range(n)) for r in range(n))
    return [row_str[i + 1] + row_str[i] for i in range(0, n * n - 1, 2)]


def summarize(real_val, samples, label):
    mu = sum(samples) / len(samples)
    sd = (sum((x - mu) ** 2 for x in samples) / len(samples)) ** 0.5
    z = (real_val - mu) / sd if sd > 0 else 0.0
    exc = sum(1 for x in samples if x >= real_val)
    print(
        f"{label}: real={real_val:.4f}, null_mean={mu:.4f} ± {sd:.4f}, "
        f"null_max={max(samples):.4f}, z={z:.2f}, exceedances={exc}/{len(samples)}"
    )
    if exc > 0 or z < 3.5:
        raise RuntimeError(f"Control failed threshold: {label} (z={z:.2f}, exc={exc})")
    return z, exc


def main():
    n_words, n_chars, c3, c2 = load_disjoint_russian_3gram()
    digits, n = load_square_digits()
    core = load_core_28_key()
    assert len(core) == 29, f"Expected 29 core letters, got {len(core)}"

    base_order = list(range(n))
    base_pairs = pairs_from_col_order(digits, n, base_order)
    real_text = "".join(core.get(p, "") for p in base_pairs)
    real_score = score_3gram(real_text, c3, c2)

    print(f"lutovinov1921no541 control (disjoint corpus: {n_words} Russian words, {n_chars} Cyrillic letters)")
    print(f"29-letter core pairs decoded: {len(real_text)} / 541 non-filler pairs ({100.0 * len(real_text) / 541:.1f}%)")

    rng = random.Random(20261222)
    codes = sorted(core.keys())
    vals = [core[k] for k in codes]
    table_null = []
    for _ in range(5000):
        v_shuf = vals[:]
        rng.shuffle(v_shuf)
        m = dict(zip(codes, v_shuf))
        table_null.append(score_3gram("".join(m.get(p, "") for p in base_pairs), c3, c2))
    summarize(real_score, table_null, "1. 5,000-trial 29-letter table-permutation control")

    col_null = []
    for _ in range(5000):
        perm = base_order[:]
        rng.shuffle(perm)
        if perm == base_order:
            continue
        p_shuf = pairs_from_col_order(digits, n, perm)
        col_null.append(score_3gram("".join(core.get(p, "") for p in p_shuf), c3, c2))
    summarize(real_score, col_null, "2. 5,000-trial 33-column transposition control")
    print("verdict: pass")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
