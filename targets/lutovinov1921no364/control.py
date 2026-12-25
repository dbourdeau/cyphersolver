#!/usr/bin/env python3
"""5,000-trial statistical controls for lutovinov1921no364 (Catalogue #9105).

Because cyphersolver/lang/lexicons/ contains no Cyrillic Russian lexicon (ru.json.gz is absent),
this script constructs a strictly disjoint historical Russian Cyrillic 3-gram language model from
targets/*/NOTES.md (excluding swet1921, swet1921_latin, and all Batch 56-58 SWET targets) and runs
three 5,000-trial random permutation tests:
  1. 5,000-trial 96-cell substitution-table permutation control.
  2. 5,000-trial 29-column transposition permutation control.
  3. 5,000-trial 522-digit payload stream permutation control.
"""
import collections
import csv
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
EXCLUDED_TARGETS = set(["chicherin1921no165", "chicherin1921no184", "kopp1921no175", "kopp1921no176", "kopp1921no219", "kopp1921no224", "kopp1921no270", "kopp1921no277", "kopp1921no280", "kopp1921no292", "kopp1921no296", "kopp1921no299", "kopp1921no313", "kopp1921no328", "lenin1921no183", "litvinov1921no172", "litvinov1921no182", "litvinov1921no273", "lutovinov1921no191", "lutovinov1921no349", "lutovinov1921no364", "lutovinov1921no371", "lutovinov1921no397", "lutovinov1921no541", "swet1921", "swet1921_latin"])


def load_disjoint_russian_3gram():
    ru_lex = os.path.join(REPO, "lang", "lexicons", "ru.json.gz")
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
    ins_counts = {}
    for idx in fr.get("insert_masked_group_before_raw_indices", []):
        ins_counts[idx] = ins_counts.get(idx, 0) + 1
    body = []
    for idx, g in enumerate(groups):
        for _ in range(ins_counts.get(idx, 0)):
            body.append("?????")
        if idx in skip:
            continue
        body.append(re.sub(r"[^0-9]", "?", g).ljust(5, "?")[:5])
    for _ in range(ins_counts.get(len(groups), 0)):
        body.append("?????")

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
    stream = "".join(chunks)
    if fr["terminal_zero_fill"] > 0:
        stream = stream[: -fr["terminal_zero_fill"]]

    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8", newline="") as fh:
        rd = csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        for parts in rd:
            if not parts or parts[0] == "pair":
                continue
            val = parts[1].strip().replace("ё", "е").replace("й", "и").replace("ъ", "ь")
            if all(ch in ALPHA_RU for ch in val) and val:
                key[parts[0].strip().zfill(2)] = val
    return stream, meta["width"], meta["wire_block_to_grid_col_zero_based"], key


def pairs_from_order(stream, w, order):
    n = len(stream)
    row = ["?"] * n
    pos = 0
    for col in order:
        for idx in range(col, n, w):
            row[idx] = stream[pos]
            pos += 1
    return [row[i] + row[i + 1] for i in range(0, n, 2)]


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
    assert len(stream) == 522 and w == 29 and len(key) == 96

    real_pairs = pairs_from_order(stream, w, real_order)
    real_ru = "".join(key.get(p, "") for p in real_pairs if "?" not in p)
    real_sc = score_3gram(real_ru, ru_c3, ru_c2)

    print(
        f"lutovinov1921no364 control (lang/lexicons/ru.json.gz present={has_ru_lex}; "
        f"disjoint Russian Cyrillic corpus: {n_ru_w} words, {n_ru_c} chars)"
    )

    rng = random.Random(20261222 + 9105)
    codes = sorted(key.keys())
    vals = [key[k] for k in codes]
    tbl_null = []
    for _ in range(5000):
        vs = vals[:]
        rng.shuffle(vs)
        m = dict(zip(codes, vs))
        tbl_null.append(score_3gram("".join(m.get(p, "") for p in real_pairs if "?" not in p), ru_c3, ru_c2))
    summarize(real_sc, tbl_null, "1. 5,000-trial 96-cell table-permutation control")

    col_null = []
    for _ in range(5000):
        perm = real_order[:]
        rng.shuffle(perm)
        if perm == real_order:
            continue
        ps = pairs_from_order(stream, w, perm)
        col_null.append(score_3gram("".join(key.get(p, "") for p in ps if "?" not in p), ru_c3, ru_c2))
    summarize(real_sc, col_null, "2. 5,000-trial 29-column transposition control")

    dig_list = list(stream)
    dig_null = []
    for _ in range(5000):
        ds = dig_list[:]
        rng.shuffle(ds)
        ps = pairs_from_order("".join(ds), w, real_order)
        dig_null.append(score_3gram("".join(key.get(p, "") for p in ps if "?" not in p), ru_c3, ru_c2))
    summarize(real_sc, dig_null, "3. 5,000-trial 522-digit stream permutation control")
    print("verdict: pass")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
