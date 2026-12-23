#!/usr/bin/env python3
"""Statistical and structural control tests for Digby 1645 (cat. 4703 & 4704).

Tests:
  1. Vincent Johansson's hypothesis (issue #2637): only multiples of 10 below 90 are nulls.
  2. Colonel Rothwell's assertion (1894): all numbers 1-89 are arbitrary/uniform nulls.
  3. Alphabetical monotonicity of the word list (91-561) and letter-digit grid (a1-u10).

All random tests use fixed seeds for deterministic reproduction.
"""
import collections
import csv
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent
L_AMBIG = {"1", "11", "12", "13", "14", "15", "17", "18"}


def is_low_strict(g):
    return g.isdigit() and 1 <= int(g) <= 89 and g not in L_AMBIG


def first_letter(v):
    w = v.split("/")[0].strip().lower().replace("(?)", "")
    return ord(w[0])


def mono_concord(pairs):
    pairs = sorted(pairs, key=lambda x: x[0])
    total = concord = 0
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            total += 1
            if pairs[j][1] >= pairs[i][1]:
                concord += 1
    adj_ok = sum(1 for i in range(len(pairs) - 1) if pairs[i + 1][1] >= pairs[i][1])
    return concord, total, adj_ok, len(pairs) - 1


def main():
    with open(HERE / "transcription.tsv", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    with open(HERE / "key.tsv", encoding="utf-8", newline="") as f:
        krows = list(csv.DictReader(f, delimiter="\t"))

    seqs = [
        [r["group"] for r in rows if r["letter"] == "4703"],
        [r["group"] for r in rows if r["letter"] == "4704"],
    ]

    low_all = [int(r["group"]) for r in rows if is_low_strict(r["group"])]
    low_20_89 = [x for x in low_all if x >= 20]
    low_1_9 = [x for x in low_all if x <= 9]
    hi_90 = [int(r["group"]) for r in rows if r["group"].isdigit() and int(r["group"]) >= 90]

    print("=== 1. JOHANSSON HYPOTHESIS (multiples of 10 below 90 as nulls) ===")
    m10_all = sum(1 for x in low_all if x % 10 == 0)
    m10_20 = sum(1 for x in low_20_89 if x % 10 == 0)
    m10_90 = sum(1 for x in hi_90 if x % 10 == 0)
    print(f"Strict 1-89 (excl 1,11-18): N={len(low_all)}, distinct={len(set(low_all))}/80, mult10={m10_all} ({m10_all/len(low_all):.1%})")
    print(f"2-9 only: N={len(low_1_9)} ({len(low_1_9)/len(low_all):.1%} of strict 1-89)")
    print(f"20-89 only: N={len(low_20_89)}, distinct={len(set(low_20_89))}/70, mult10={m10_20} ({m10_20/len(low_20_89):.1%})")
    print(f"90+ word list (control): N={len(hi_90)}, mult10={m10_90} ({m10_90/len(hi_90):.1%})")

    rng = random.Random(2026)
    T = 20000
    dom80 = [x for x in range(2, 90) if not (11 <= x <= 19)]
    p_m10_all = sum(1 for _ in range(T) if sum(1 for _ in range(len(low_all)) if rng.choice(dom80) % 10 == 0) <= m10_all) / T
    p_m10_20 = sum(1 for _ in range(T) if sum(1 for _ in range(len(low_20_89)) if rng.randint(20, 89) % 10 == 0) <= m10_20) / T
    print(f"Monte Carlo P(mult10 <= {m10_all} in 80-slot domain, N={len(low_all)}) = {p_m10_all:.5f}")
    print(f"Monte Carlo P(mult10 <= {m10_20} in 20..89, N={len(low_20_89)}) = {p_m10_20:.5f}")

    # Run-length histogram (strict 1-89)
    hist = collections.Counter()
    for seq in seqs:
        cur = 0
        for g in seq:
            if is_low_strict(g):
                cur += 1
            elif cur:
                hist[cur] += 1
                cur = 0
        if cur:
            hist[cur] += 1
    print(f"Strict 1-89 run-length histogram: {sorted(hist.items())}")

    print("\n=== 2. ROTHWELL UNIFORM-NULLS TEST ON 1-89 ===")
    def ic(arr):
        c = collections.Counter(arr)
        n = len(arr)
        return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

    ic_20 = ic(low_20_89)
    no79 = [x for x in low_20_89 if x != 79]
    ic_no79 = ic(no79)
    p_ic_20 = sum(1 for _ in range(T) if ic([rng.randint(20, 89) for _ in range(len(low_20_89))]) >= ic_20) / T
    p_ic_no79 = sum(1 for _ in range(T) if ic([rng.randint(20, 88) for _ in range(len(no79))]) >= ic_no79) / T
    print(f"20-89 IC={ic_20:.4f} (unif 0.0143), p={p_ic_20:.5f}")
    print(f"20-89 excl 79 IC={ic_no79:.4f} (unif 0.0145), p={p_ic_no79:.5f}")

    s3_20 = [int(g) for g in seqs[0] if is_low_strict(g) and int(g) >= 20]
    s4_20 = [int(g) for g in seqs[1] if is_low_strict(g) and int(g) >= 20]
    ov_20 = len(set(s3_20) & set(s4_20))
    p_ov_20 = sum(
        1 for _ in range(T)
        if len(set(rng.choices(range(70), k=len(s3_20))) & set(rng.choices(range(70), k=len(s4_20)))) >= ov_20
    ) / T
    print(f"20-89 cross-letter overlap: {ov_20} (4703 has {len(set(s3_20))}, 4704 has {len(set(s4_20))}), p(uniform)={p_ov_20:.5f}")

    # Doubleton (1,1) split test
    s3_all = [int(g) for g in seqs[0] if is_low_strict(g)]
    s4_all = [int(g) for g in seqs[1] if is_low_strict(g)]
    pool = s3_all + s4_all
    cnt = collections.Counter(pool)
    twos = sorted(k for k, v in cnt.items() if v == 2)
    obs_11 = sum(1 for k in twos if k in set(s3_all) and k in set(s4_all))
    ge_11 = 0
    for _ in range(T):
        pp = list(pool)
        rng.shuffle(pp)
        a, b = set(pp[:len(s3_all)]), set(pp[len(s3_all):])
        if sum(1 for k in twos if k in a and k in b) >= obs_11:
            ge_11 += 1
    print(f"Doubletons (count==2): {twos}; split (1,1) = {obs_11}/{len(twos)}, p(perm)={ge_11/T:.5f}")

    # Repeated n-grams touching strict 1-89 (permute observed low tokens across low slots)
    pos_all = [(si, ti) for si, seq in enumerate(seqs) for ti, g in enumerate(seq) if is_low_strict(g)]
    vals_all = [seqs[si][ti] for si, ti in pos_all]
    rare_set = {k for k, v in collections.Counter(vals_all).items() if v <= 4}

    def rep_stats(sl):
        bg_all = collections.Counter()
        bg_rare = collections.Counter()
        tg_all = collections.Counter()
        for seq in sl:
            for i in range(len(seq) - 1):
                a, b = seq[i], seq[i + 1]
                if is_low_strict(a) or is_low_strict(b):
                    bg_all[(a, b)] += 1
                if (is_low_strict(a) and a in rare_set) or (is_low_strict(b) and b in rare_set):
                    bg_rare[(a, b)] += 1
            for i in range(len(seq) - 2):
                a, b, d = seq[i], seq[i + 1], seq[i + 2]
                if is_low_strict(a) or is_low_strict(b) or is_low_strict(d):
                    tg_all[(a, b, d)] += 1
        return (
            sum(v - 1 for v in bg_all.values() if v >= 2),
            sum(v - 1 for v in bg_rare.values() if v >= 2),
            sum(v - 1 for v in tg_all.values() if v >= 2),
            [k for k, v in bg_all.items() if v >= 2],
            [k for k, v in bg_rare.items() if v >= 2],
            [k for k, v in tg_all.items() if v >= 2],
        )

    obs_bg, obs_bgr, obs_tg, l_bg, l_bgr, l_tg = rep_stats(seqs)
    s_bg = s_bgr = s_tg = 0
    ge_bg = ge_bgr = ge_tg = 0
    for _ in range(T):
        sl = [list(seq) for seq in seqs]
        perm = list(vals_all)
        rng.shuffle(perm)
        for (si, ti), v in zip(pos_all, perm):
            sl[si][ti] = v
        rb, rbr, rt, _, _, _ = rep_stats(sl)
        s_bg += rb
        s_bgr += rbr
        s_tg += rt
        if rb >= obs_bg:
            ge_bg += 1
        if rbr >= obs_bgr:
            ge_bgr += 1
        if rt >= obs_tg:
            ge_tg += 1
    print(f"Low-touch repeated bigrams: obs={obs_bg}, perm_mean={s_bg/T:.2f}, p={ge_bg/T:.5f}, items={sorted(l_bg)}")
    print(f"Rare-low (freq<=4) repeated bigrams: obs={obs_bgr}, perm_mean={s_bgr/T:.2f}, p={ge_bgr/T:.5f}, items={sorted(l_bgr)}")
    print(f"Low-touch repeated trigrams: obs={obs_tg}, perm_mean={s_tg/T:.2f}, p={ge_tg/T:.5f}, items={sorted(l_tg)}")

    # Keep {6,8,9,79} fixed, permute only rare low
    hi_low = {"6", "8", "9", "79"}
    pos_r = [(si, ti) for si, ti in pos_all if seqs[si][ti] not in hi_low]
    vals_r = [seqs[si][ti] for si, ti in pos_r]
    s_bgr2 = ge_bgr2 = 0
    for _ in range(T):
        sl = [list(seq) for seq in seqs]
        perm = list(vals_r)
        rng.shuffle(perm)
        for (si, ti), v in zip(pos_r, perm):
            sl[si][ti] = v
        _, rbr, _, _, _, _ = rep_stats(sl)
        s_bgr2 += rbr
        if rbr >= obs_bgr:
            ge_bgr2 += 1
    print(f"Rare-low repeated bigrams (6,8,9,79 fixed): obs={obs_bgr}, perm_mean={s_bgr2/T:.2f}, p={ge_bgr2/T:.5f}")

    print("\n=== 3. ALPHABETICAL MONOTONICITY CONTROLS (5000 shuffles) ===")
    M = 5000
    wl_sure = [(int(r["group"]), first_letter(r["value"])) for r in krows if r["table"] == "word list" and r["status"] == "sure"]
    wl_all = [(int(r["group"]), first_letter(r["value"])) for r in krows if r["table"] == "word list" and r["value"] and r["status"] != "listed_no_value"]
    gr_sure = [(r["group"][0], first_letter(r["value"])) for r in krows if r["table"] == "letter-digit grid" and r["status"] == "sure"]
    gr_all = [(r["group"][0], first_letter(r["value"])) for r in krows if r["table"] == "letter-digit grid" and r["value"] and r["status"] not in ("listed_no_value", "refuted")]
    for name, arr in [
        ("word list sure", wl_sure),
        ("word list sure+guess", wl_all),
        ("grid sure", gr_sure),
        ("grid sure+guess", gr_all),
    ]:
        c, tot, aok, atot = mono_concord(arr)
        ks = [x[0] for x in arr]
        vs = [x[1] for x in arr]
        ge = 0
        ms = 0
        for _ in range(M):
            pv = list(vs)
            rng.shuffle(pv)
            sc, _, _, _ = mono_concord(list(zip(ks, pv)))
            ms += sc
            if sc >= c:
                ge += 1
        print(f"{name:22s}: concord={c:3d}/{tot:3d} ({c/tot:.3f}), adj_ok={aok}/{atot}, shuf_mean={ms/M:.1f}, p={ge/M:.5f}")


if __name__ == "__main__":
    main()
