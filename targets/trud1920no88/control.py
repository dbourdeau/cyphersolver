#!/usr/bin/env python3
"""5,000-trial statistical controls and 100-shift sweep for trud1920no88 (Catalogue #6964).

Inspects cyphersolver/lang/lexicons/ and builds a strictly disjoint historical
Russian Cyrillic 3-gram language model from targets/*/NOTES.md (excluding all
trud*, natisk*, burja*, kaspij*, and kwadrat* targets) to run:
  1. 5,000-trial key-table permutation control.
  2. 5,000-trial within-message valued-pair shuffle control.
  3. Complete 100-shift sweep (shifts 0..99) proving shift 99 uniqueness.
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
        if any(tslug.startswith(p) for p in ("trud", "natisk", "burja", "kaspij", "kwadrat")):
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

    rng = random.Random(20261223 ^ 6964)
    keys_list = sorted(key.keys())
    vals_list = [key[k] for k in keys_list]

    null1, exc1 = [], 0
    for _ in range(5000):
        shuf = vals_list[:]
        rng.shuffle(shuf)
        mp = dict(zip(keys_list, shuf))
        sc = score_3gram("".join(mp.get(p, "") for p in pairs), c3, c2)
        null1.append(sc)
        if sc >= real_sc:
            exc1 += 1
    m1 = sum(null1) / len(null1)
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in null1) / len(null1))
    z1 = (real_sc - m1) / sd1

    valued_pairs = [p for p in pairs if p in key]
    null2, exc2 = [], 0
    for _ in range(5000):
        sh = valued_pairs[:]
        rng.shuffle(sh)
        sc = score_3gram("".join(key[p] for p in sh), c3, c2)
        null2.append(sc)
        if sc >= real_sc:
            exc2 += 1
    m2 = sum(null2) / len(null2)
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in null2) / len(null2))
    z2 = (real_sc - m2) / sd2

    # 100-shift sweep on original written pairs
    written_pairs = [f"{(int(p) + 1) % 100:02d}" for p in pairs]
    other_shifts = []
    for sh in range(100):
        if sh == 99:
            continue
        t_sh = "".join(key.get(f"{(int(wp) + sh) % 100:02d}", "") for wp in written_pairs)
        sc_sh = score_3gram(t_sh, c3, c2) if len(t_sh) >= 15 else -10.0
        other_shifts.append((sc_sh, sh))
    best_other_sc, best_other_sh = max(other_shifts)

    verdict = "pass" if (exc1 == 0 and exc2 == 0 and z1 >= 3.5 and z2 >= 3.5 and real_sc > best_other_sc + 0.5) else "fail"
    res = {
        "target": "trud1920no88",
        "catalogue_id": 6964,
        "lexicons_checked": n_lex,
        "disjoint_russian_corpus_words": n_words,
        "disjoint_russian_corpus_chars": n_chars,
        "pairs_total": len(pairs),
        "pairs_valued": len(valued_pairs),
        "real_score_shift99": round(real_sc, 6),
        "best_other_shift": {"shift": best_other_sh, "score": round(best_other_sc, 6)},
        "control_1_key_permutation_5000": {
            "trials": 5000, "exceedances": exc1, "mean": round(m1, 6), "sd": round(sd1, 6), "z": round(z1, 2)
        },
        "control_2_pair_shuffle_5000": {
            "trials": 5000, "exceedances": exc2, "mean": round(m2, 6), "sd": round(sd2, 6), "z": round(z2, 2)
        },
        "verdict": verdict,
    }
    print(json.dumps(res, indent=2))
    if verdict != "pass":
        sys.exit(1)


if __name__ == "__main__":
    main()
