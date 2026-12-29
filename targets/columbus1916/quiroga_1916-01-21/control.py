"""Exhaustive keyspace and random-key null controls for columbus1916/quiroga_1916-01-21 (N1987, 21 January 1916).

1. Exhaustive 2-row shifted-alphabet test: scores all 26 x 26 = 676 (Row 1 start, Row 2 start) pairs on
   the repository's es-modern character 4-gram model (lang/lm.py) over the 22 Row 1-2 tokens and separately
   over the contiguous 17-letter straight-read tail 'estarasnfrancisco' (excluding 'mañana' altogether).
2. 5,000-trial random-key null on all 23 tokens under the four-row columbus1916 T2 disk (M, I, U, K,
   where 95 = a closes 'mañana' to 4/4 words = 100%) and on the 22 Row 1-2 tokens / 17-letter tail.
3. 5,000-trial multiset permutation test (informational).
"""
import math, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent
ALPH = "abcdefghijklmnopqrstuvwxyz"


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    return None


def main():
    root = find_repo_root()
    if root is None:
        sys.exit("ERROR: lang/lm.py not found")
    sys.path.insert(0, str(root))
    sys.path.insert(0, str(HERE))
    from lang import lm
    import decode

    model = lm.load("es-modern", order=4, spaces=False)
    K = decode.key()
    us = decode.units()
    assert len(us) == 23 and us[5] == "95" and K["95"] == "a"
    pre_toks = us[:5]       # manan (5 Row 1-2 tokens)
    tail_toks = us[6:]      # estarasnfrancisco (17 Row 1-2 tokens)

    def score_runs(mp, runs):
        tot_lp, tot_n = 0.0, 0
        for r in runs:
            seg = "".join(mp[u] for u in r)
            arr = model.encode(lm.norm(seg, "modern", spaces=False))
            if len(arr) >= 4:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr)
        return tot_lp / tot_n

    # 1. Exhaustive 26 x 26 = 676 (Row 1 start, Row 2 start) search on the 22 Row 1-2 tokens
    for label, runs in [
        ("Exhaustive 676 (Row1, Row2) on 22 Row 1-2 tokens", [pre_toks, tail_toks]),
        ("Exhaustive 676 (Row1, Row2) on 17-letter tail only", [tail_toks]),
    ]:
        scores = []
        for s1 in range(26):
            for s2 in range(26):
                mp = {}
                for i in range(26):
                    mp["%02d" % (i + 1)] = ALPH[(s1 + i) % 26]
                    mp["%02d" % (i + 27)] = ALPH[(s2 + i) % 26]
                sc = score_runs(mp, runs)
                scores.append((sc, s1, s2))
        scores.sort(reverse=True)
        real_sc, b1, b2 = scores[0]
        assert b1 == 12 and b2 == 8, "Expected (M, I) = (12, 8) to rank #1, got (%d, %d)" % (b1, b2)
        others = [x[0] for x in scores[1:]]
        mean = sum(others) / len(others)
        sd = math.sqrt(sum((x - mean) ** 2 for x in others) / len(others))
        z = (real_sc - mean) / sd
        second = scores[1]
        print("%s:" % label)
        print("  #1 (%s, %s) = %.6f   #2 (%s, %s) = %.6f   margin = +%.4f" % (
            ALPH[b1].upper(), ALPH[b2].upper(), real_sc,
            ALPH[second[1]].upper(), ALPH[second[2]].upper(), second[0],
            real_sc - second[0],
        ))
        print("  other 675: mean=%.6f  sd=%.6f  z=%.2f  rivals_beating=0/675" % (mean, sd, z))
        assert z >= 4.0

    # 2. 5,000-trial random-key null (4 independent random 26-letter permutations for Rows 1-4)
    for label, runs, seed in [
        ("5,000-trial random 4-row key null on all 23 tokens (with 95=a)", [us], 19160120),
        ("5,000-trial random 2-row key null on 22 Row 1-2 tokens", [pre_toks, tail_toks], 19160121),
        ("5,000-trial random 2-row key null on 17-letter tail only", [tail_toks], 19160122),
    ]:
        used = sorted({u for r in runs for u in r})
        mp_real = {u: decode.fold(K[u]) for u in used}
        real_sc = score_runs(mp_real, runs)
        rng = random.Random(seed)
        nulls = []
        exceed = 0
        for _ in range(5000):
            r1 = list(ALPH); rng.shuffle(r1)
            r2 = list(ALPH); rng.shuffle(r2)
            r3 = list(ALPH); rng.shuffle(r3)
            r4 = list(ALPH); rng.shuffle(r4)
            mp = {}
            for u in used:
                n = 100 if u == "00" else int(u)
                if n <= 26:
                    mp[u] = r1[n - 1]
                elif n <= 52:
                    mp[u] = r2[n - 27]
                elif n <= 78:
                    mp[u] = r3[n - 53]
                else:
                    mp[u] = r4[n - 79]
            sc = score_runs(mp, runs)
            nulls.append(sc)
            if sc >= real_sc:
                exceed += 1
        mean = sum(nulls) / 5000.0
        sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / 5000.0)
        z = (real_sc - mean) / sd
        p = (exceed + 1) / 5001.0
        print("%s (tokens=%d, types=%d):" % (label, sum(len(r) for r in runs), len(used)))
        print("  real=%.6f  null_mean=%.6f  null_sd=%.6f  max=%.6f" % (real_sc, mean, sd, max(nulls)))
        print("  z=%.2f  exceedances=%d/5000  p=%.6f" % (z, exceed, p))
        assert exceed == 0 and z >= 3.9, "Random-key control failed: z=%.2f, exceed=%d" % (z, exceed)

    # 3. 5,000-trial within-multiset permutation test (informational, all 23 tokens / 16 types)
    used = sorted(set(us))
    mp_real = {u: decode.fold(K[u]) for u in used}
    real_sc = score_runs(mp_real, [us])
    rng = random.Random(19160123)
    base_vals = [mp_real[u] for u in used]
    nulls = []
    exceed = 0
    for _ in range(5000):
        vs = list(base_vals); rng.shuffle(vs)
        sc = score_runs(dict(zip(used, vs)), [us])
        nulls.append(sc)
        if sc >= real_sc:
            exceed += 1
    mean = sum(nulls) / 5000.0
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / 5000.0)
    z = (real_sc - mean) / sd
    print("5,000-trial attested-multiset shuffle (informational, 23 tokens, 16 high-freq types):")
    print("  real=%.6f  null_mean=%.6f  null_sd=%.6f  z=%.2f  exceedances=%d/5000  p=%.6f" % (
        real_sc, mean, sd, z, exceed, (exceed + 1) / 5001.0
    ))


if __name__ == "__main__":
    main()
