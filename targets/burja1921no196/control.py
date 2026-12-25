#!/usr/bin/env python3
"""5,000-trial statistical controls for burja1921no196 (Catalogue #11174).

Inspects cyphersolver/lang/lexicons/ and builds a strictly disjoint historical
Russian Cyrillic 3-gram language model from targets/*/NOTES.md (excluding all
burja*, trud*, natisk*, kaspij*, and kwadrat* targets) to run:
  1. 5,000-trial key-table permutation control on segmented stream.
  2. 5,000-trial key-table permutation control on completely unsegmented raw offset-0 stream.
  3. 5,000-trial ciphertext digit-stream shuffle control.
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
sys.path.insert(0, HERE)
import replay  # noqa: E402

ALPHA_RU = "абвгдежзиклмнопрстуфхцчшщыьэюя"


def load_disjoint_model():
    lex_dir = os.path.join(REPO, "lang", "lexicons")
    lex_files = sorted(os.listdir(lex_dir)) if os.path.isdir(lex_dir) else []
    words = []
    for path in sorted(glob.glob(os.path.join(REPO, "targets", "*", "NOTES.md"))):
        tslug = os.path.basename(os.path.dirname(path))
        if any(tslug.startswith(p) for p in ("burja", "trud", "natisk", "kaspij", "kwadrat")):
            continue
        with open(path, encoding="utf-8", errors="ignore") as fh:
            txt = fh.read()
        for w in re.findall(r"[а-яА-ЯёЁ]{2,}", txt):
            words.append(w.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь"))
    corpus = "".join(ch for w in words for ch in w if ch in ALPHA_RU)
    c3 = collections.Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    c2 = collections.Counter(corpus[i : i + 2] for i in range(len(corpus) - 2))
    return len(lex_files), len(words), len(corpus), c3, c2


def score_3gram(text, c3, c2):
    aset = set(ALPHA_RU)
    st = "".join(ch for ch in text.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь") if ch in aset)
    if len(st) < 3:
        return -10.0
    v = len(ALPHA_RU)
    tot = 0.0
    for i in range(len(st) - 2):
        tot += math.log((c3[st[i : i + 3]] + 0.1) / (c2[st[i : i + 2]] + 0.1 * v))
    return tot / (len(st) - 2)


def main():
    n_lex, n_words, n_chars, c3, c2 = load_disjoint_model()
    key = replay._load_key()
    pairs = replay.extract_pairs()
    real_text = "".join(key.get(p, "") for p in pairs)
    real_sc = score_3gram(real_text, c3, c2)

    raw_d = replay.raw_digit_stream()
    raw_pairs = [raw_d[i : i + 2] for i in range(0, len(raw_d) - 1, 2)]
    raw_sc = score_3gram("".join(key.get(p, "") for p in raw_pairs), c3, c2)

    rng = random.Random(20261223 ^ 11174)
    keys_list = sorted(key.keys())
    vals_list = [key[k] for k in keys_list]

    null1, exc1 = [], 0
    null_raw, exc_raw = [], 0
    for _ in range(5000):
        shuf = vals_list[:]
        rng.shuffle(shuf)
        mp = dict(zip(keys_list, shuf))
        sc = score_3gram("".join(mp.get(p, "") for p in pairs), c3, c2)
        null1.append(sc)
        if sc >= real_sc:
            exc1 += 1
        scr = score_3gram("".join(mp.get(p, "") for p in raw_pairs), c3, c2)
        null_raw.append(scr)
        if scr >= raw_sc:
            exc_raw += 1

    m1 = sum(null1) / len(null1)
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in null1) / len(null1))
    z1 = (real_sc - m1) / sd1

    mr = sum(null_raw) / len(null_raw)
    sdr = math.sqrt(sum((x - mr) ** 2 for x in null_raw) / len(null_raw))
    zr = (raw_sc - mr) / sdr

    all_digs = list("".join(pairs))
    null2, exc2 = [], 0
    for _ in range(5000):
        shuf_d = all_digs[:]
        rng.shuffle(shuf_d)
        sp = [shuf_d[i] + shuf_d[i + 1] for i in range(0, len(shuf_d) - 1, 2)]
        sc = score_3gram("".join(key.get(p, "") for p in sp), c3, c2)
        null2.append(sc)
        if sc >= real_sc:
            exc2 += 1
    m2 = sum(null2) / len(null2)
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in null2) / len(null2))
    z2 = (real_sc - m2) / sd2

    verdict = "pass" if (exc1 == 0 and exc_raw == 0 and exc2 == 0 and z1 >= 3.5 and zr >= 3.5 and z2 >= 3.5) else "fail"
    res = {
        "target": "burja1921no196",
        "catalogue_id": 11174,
        "lexicons_checked": n_lex,
        "disjoint_russian_corpus_words": n_words,
        "disjoint_russian_corpus_chars": n_chars,
        "pairs_scored": len(pairs),
        "real_score": round(real_sc, 6),
        "raw_unsegmented_score": round(raw_sc, 6),
        "control_1_key_permutation_5000": {
            "trials": 5000, "exceedances": exc1, "mean": round(m1, 6), "sd": round(sd1, 6), "z": round(z1, 2)
        },
        "control_2_unsegmented_raw_key_permutation_5000": {
            "trials": 5000, "exceedances": exc_raw, "mean": round(mr, 6), "sd": round(sdr, 6), "z": round(zr, 2)
        },
        "control_3_digit_shuffle_5000": {
            "trials": 5000, "exceedances": exc2, "mean": round(m2, 6), "sd": round(sd2, 6), "z": round(z2, 2)
        },
        "verdict": verdict,
    }
    print(json.dumps(res, indent=2))
    if verdict != "pass":
        sys.exit(1)


if __name__ == "__main__":
    main()
