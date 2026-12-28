#!/usr/bin/env python3
"""Statistical permutation controls for targets/pokotilov1900 (Russo-Chinese Bank Figure Code A).

Control 1 (Primary, ciphertext-only, non-circular — tests Lasry's day bijection, not the 7 new roots):
  Permutes George Lasry's 100-entry even-Julian-day -> odd-Julian-day two-digit prefix bijection
  5,000 times at random (seed=1900) and measures cross-day 4-digit root coincidences
  between the 12 odd-day and 11 even-day telegrams (both distinct shared 4-digit roots
  and total cross-day equal-root token pairs). Uses zero plaintext or codebook glosses;
  this validates Lasry's day bijection rather than the 7 newly added codebook roots.

Control 2 (Secondary, fitted-table lexical check — NOT a blind test):
  Permutes the Russian glosses across the 435 4-digit codebook entries 5,000 times
  and counts recurring Russian word bigrams across the 23 decoded telegrams.
"""
import collections
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import decode

N_PERM = 5000
SEED = 1900


def main():
    even_to_odd, key_4d, key_3d, key_cw, key_lt = decode.load_tables()

    odd_roots = collections.Counter()
    even_raw_roots = collections.Counter()
    for img_id, cid, date, is_even in decode.TELEGRAMS:
        for raw in decode.parse_tokens(img_id):
            clean = raw.strip(".,;:()")
            if re.fullmatch(r"\d{4,6}", clean):
                root = clean[-4:]
                if is_even:
                    even_raw_roots[root] += 1
                else:
                    odd_roots[root] += 1

    def score_bijection(mapping):
        shared_types = 0
        cross_pairs = 0
        for raw_r, cnt in even_raw_roots.items():
            mapped = mapping[raw_r[:2]] + raw_r[2:]
            oc = odd_roots.get(mapped, 0)
            if oc:
                shared_types += 1
                cross_pairs += cnt * oc
        return shared_types, cross_pairs

    real_types, real_pairs = score_bijection(even_to_odd)

    rng = random.Random(SEED)
    keys = sorted(even_to_odd.keys())
    vals = [even_to_odd[k] for k in keys]

    null_types = []
    null_pairs = []
    ge_types = 0
    ge_pairs = 0
    for _ in range(N_PERM):
        perm = vals[:]
        rng.shuffle(perm)
        mp = dict(zip(keys, perm))
        st, cp = score_bijection(mp)
        null_types.append(st)
        null_pairs.append(cp)
        if st >= real_types:
            ge_types += 1
        if cp >= real_pairs:
            ge_pairs += 1

    def stats(real, arr, ge):
        mean = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mean) ** 2 for x in arr) / len(arr))
        z = (real - mean) / sd if sd > 0 else 0.0
        return mean, sd, max(arr), z, ge

    mt, sdt, mxt, zt, get_ = stats(real_types, null_types, ge_types)
    mp_, sdp, mxp, zp, gep = stats(real_pairs, null_pairs, ge_pairs)

    print("=== Control 1: Ciphertext-Only Test of Lasry's Even/Odd Day Bijection (5,000 permutations; does not test the 7 new roots) ===")
    print(f"Odd-day 4-digit tokens:  {sum(odd_roots.values())} ({len(odd_roots)} distinct roots)")
    print(f"Even-day 4-digit tokens: {sum(even_raw_roots.values())} ({len(even_raw_roots)} distinct roots)")
    print(f"Shared distinct 4-digit roots: real={real_types} vs null={mt:.3f} +/- {sdt:.3f} (max={mxt}), z={zt:.2f}, exceedances={get_}/{N_PERM}")
    print(f"Cross-day equal-root pairs:    real={real_pairs} vs null={mp_:.3f} +/- {sdp:.3f} (max={mxp}), z={zp:.2f}, exceedances={gep}/{N_PERM}")

    # Control 2: Secondary fitted-table lexical bigram check (explicitly NOT a blind test)
    # Collect sequences of odd-day 4-digit roots per telegram
    seqs = []
    for img_id, cid, date, is_even in decode.TELEGRAMS:
        seq = []
        for raw in decode.parse_tokens(img_id):
            clean = raw.strip(".,;:()")
            if re.fullmatch(r"\d{4,6}", clean):
                root = clean[-4:]
                odd_r = (even_to_odd[root[:2]] + root[2:]) if is_even else root
                if odd_r in key_4d:
                    seq.append(odd_r)
                else:
                    seq.append(None)
            else:
                seq.append(None)
        seqs.append(seq)

    # Known frequent Russian diplomatic/telegraphic bigrams (pre-1918 orthography)
    TARGET_BIGRAMS = {
        ("положеніе", "дѣло"), ("желѣзная дорога", "станція"), ("анти-", "христіан-"),
        ("нашъ", "посланникъ"), ("отрядъ", "войско"), ("посланникъ", "телеграфировать"),
        ("движеніе", "на"), ("на", "Пекинъ"), ("изъ", "Пекинъ"), ("въ", "Пекинъ"),
        ("что", "онъ"), ("что", "они"), ("такъ какъ", "не"), ("не", "быть"),
        ("не", "мочь"), ("можетъ", "быть"), ("по", "дорога"), ("два", "тысяча"),
        ("со", "сторона"), ("въ виду", "что"), ("членъ", "нашъ"), ("одинъ", "изъ"),
        ("первый", "два"), ("самый", "ожесточенный"), ("врагъ", "иностранецъ"),
        ("отецъ", "наслѣдникъ"), ("о", "назначеніе"), ("указъ", "назначеніе"),
        ("около", "два"), ("два", "мѣсяцъ"), ("о", "подавленіе"), ("подавленіе", "движеніе"),
        ("значительный", "отрядъ"), ("свой", "помѣщеніе"), ("русскій", "и"),
        ("и", "французскій"), ("отрядъ", "казакъ"), ("императрица", "мать"),
        ("высшій", "правительство"), ("явный", "сочувствіе"), ("на", "положеніе"),
    }

    def score_lex(kmap):
        hits = 0
        for seq in seqs:
            for a, b in zip(seq, seq[1:]):
                if a is not None and b is not None:
                    if (kmap[a], kmap[b]) in TARGET_BIGRAMS:
                        hits += 1
        return hits

    real_lex = score_lex(key_4d)
    k4_keys = sorted(key_4d.keys())
    k4_vals = [key_4d[k] for k in k4_keys]
    null_lex = []
    ge_lex = 0
    for _ in range(N_PERM):
        perm = k4_vals[:]
        rng.shuffle(perm)
        mp = dict(zip(k4_keys, perm))
        sc = score_lex(mp)
        null_lex.append(sc)
        if sc >= real_lex:
            ge_lex += 1
    ml, sdl, mxl, zl, gel = stats(real_lex, null_lex, ge_lex)
    print("\n=== Control 2: Fitted-Table Lexical Bigram Check (5,000 permutations; non-blind, fitted table) ===")
    print(f"Russian diplomatic bigram hits: real={real_lex} vs null={ml:.3f} +/- {sdl:.3f} (max={mxl}), z={zl:.2f}, exceedances={gel}/{N_PERM}")


if __name__ == "__main__":
    main()
