#!/usr/bin/env python3
"""5,000-trial statistical controls for litvinov1921no273 (Catalogue #9031).

Because cyphersolver/lang/lexicons/ contains no Cyrillic Russian lexicon (ru.json.gz is absent;
checked lang/lexicons/), this script follows the repository's Cyrillic control standard
(matching lutovinov1921no541/control.py) by constructing a strictly disjoint historical Russian
Cyrillic 3-gram language model from targets/*/NOTES.md (excluding litvinov1921no273 and swet1921)
and running three 5,000-trial random permutation tests:

  1. 5,000-trial 96-cell substitution-table permutation control (shuffling the 96 alphabetic and
     digraph assignments of targets/swet1921/key.tsv while holding the 22-column Order 091 fixed).
  2. 5,000-trial 22-column transposition permutation control (shuffling the 22 column positions
     while holding the frozen targets/swet1921/key.tsv table fixed).
  3. 5,000-trial digit-stream permutation control (shuffling the 482 payload digits prior to the
     22-column Order 091 readout and frozen swet1921/key.tsv lookup).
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
ALPHA_RU = "абвгдежзиклмнопрстуфхцчшщыьэюя"
EXCLUDED_TARGETS = {"litvinov1921no273", "swet1921"}


def load_disjoint_russian_3gram():
    lex_dir = os.path.join(REPO, "lang", "lexicons")
    ru_lex = os.path.join(lex_dir, "ru.json.gz")
    has_ru_lex = os.path.exists(ru_lex)
    words = []
    for path in sorted(glob.glob(os.path.join(REPO, "targets", "*", "NOTES.md"))):
        slug = os.path.basename(os.path.dirname(path))
        if slug in EXCLUDED_TARGETS:
            continue
        with open(path, encoding="utf-8", errors="ignore") as fh:
            txt = fh.read()
        for w in re.findall(r"[а-яА-ЯёЁ]{2,}", txt):
            words.append(w.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь"))
    corpus = "".join(ch for w in words for ch in w if ch in ALPHA_RU)
    if len(corpus) < 5000:
        raise RuntimeError(f"Disjoint Russian corpus too small ({len(corpus)} chars)")
    c3 = collections.Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    c2 = collections.Counter(corpus[i : i + 2] for i in range(len(corpus) - 2))
    return has_ru_lex, len(words), len(corpus), c3, c2


def score_3gram(text, c3, c2):
    v = len(ALPHA_RU)
    aset = set(ALPHA_RU)
    letters = [ch for ch in text if ch in aset]
    if len(letters) < 3:
        return -10.0
    st = "".join(letters)
    tot = 0.0
    for i in range(len(st) - 2):
        tot += math.log((c3[st[i : i + 3]] + 0.05) / (c2[st[i : i + 2]] + 0.05 * v))
    return tot / (len(st) - 2)


def load_payload_and_key():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    groups = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s and not s.startswith("#"):
                groups.extend(s.split())
    fr = meta["framing"]
    skip = {fr["opener_group_index"]} | set(fr["counter_group_indices"]) | set(fr["drop_duplicate_group_indices"])
    body = [g for idx, g in enumerate(groups) if idx not in skip]
    early_set = set(fr["early_indicator_body_groups_zero_based"])
    d_idx = fr["early_indicator_digit_index"]
    late_set = set(fr["late_indicator_body_groups_zero_based"])
    chunks = []
    for i, g in enumerate(body):
        if i in early_set:
            chunks.append(g[:d_idx] + g[d_idx + 1 :])
        elif i in late_set:
            continue
        else:
            chunks.append(g)
    stream = "".join(chunks)[: -fr["terminal_zero_fill"]]

    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if not parts or parts[0] == "pair":
                continue
            val = parts[1].strip().replace("ё", "е").replace("й", "и").replace("ъ", "ь")
            if all(ch in ALPHA_RU for ch in val) and val:
                key[parts[0].strip()] = val
    return stream, meta["width"], meta["wire_block_to_grid_col_zero_based"], key


def pairs_from_order(stream, w, order):
    n = len(stream)
    h, r_rem = n // w, n % w
    grid = [""] * n
    pos = 0
    for col in order:
        clen = (h + 1) if col < r_rem else h
        for r in range(clen):
            grid[r * w + col] = stream[pos]
            pos += 1
    return [grid[i] + grid[i + 1] for i in range(0, n, 2)]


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
    has_ru_lex, n_ru_w, n_ru_c, ru_c3, ru_c2 = load_disjoint_russian_3gram()
    stream, w, real_order, key = load_payload_and_key()
    assert len(stream) == 482 and w == 22 and len(key) == 96

    real_pairs = pairs_from_order(stream, w, real_order)
    real_ru = "".join(key.get(p, "") for p in real_pairs)
    real_sc = score_3gram(real_ru, ru_c3, ru_c2)

    print(
        f"litvinov1921no273 control (lang/lexicons/ru.json.gz present={has_ru_lex}; "
        f"disjoint Russian Cyrillic corpus: {n_ru_w} words, {n_ru_c} chars)"
    )

    rng = random.Random(20261222)
    codes = sorted(key.keys())
    vals = [key[k] for k in codes]
    tbl_null = []
    for _ in range(5000):
        vs = vals[:]
        rng.shuffle(vs)
        m = dict(zip(codes, vs))
        tbl_null.append(score_3gram("".join(m.get(p, "") for p in real_pairs), ru_c3, ru_c2))
    summarize(real_sc, tbl_null, "1. 5,000-trial 96-cell table-permutation control")

    col_null = []
    for _ in range(5000):
        perm = real_order[:]
        rng.shuffle(perm)
        if perm == real_order:
            continue
        ps = pairs_from_order(stream, w, perm)
        col_null.append(score_3gram("".join(key.get(p, "") for p in ps), ru_c3, ru_c2))
    summarize(real_sc, col_null, "2. 5,000-trial 22-column transposition control")

    dig_list = list(stream)
    dig_null = []
    for _ in range(5000):
        ds = dig_list[:]
        rng.shuffle(ds)
        ps = pairs_from_order("".join(ds), w, real_order)
        dig_null.append(score_3gram("".join(key.get(p, "") for p in ps), ru_c3, ru_c2))
    summarize(real_sc, dig_null, "3. 5,000-trial 482-digit stream permutation control")
    print("verdict: pass")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
