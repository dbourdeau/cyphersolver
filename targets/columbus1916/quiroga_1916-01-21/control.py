"""Exhaustive keyspace and random-key null controls for quiroga1916 (N1987, 21 January 1916).

1. Exhaustive 2-row shifted-alphabet test: scores all 26 x 26 = 676 (Row 1 start, Row 2 start) pairs on
   the repository's es-modern character 4-gram model (lang/lm.py) over the 22 mapped tokens and separately
   over the contiguous 17-letter straight-read tail 'estarasnfrancisco' (excluding 'mañan[a]' altogether).
2. 5,000-trial random 2-row homophonic alphabet test: assigns each of the 15 distinct attested numbers a
   random letter from the 26-letter alphabet (matching the random-key null of docs/_validate.py).
3. 5,000-trial multiset permutation test (reported for completeness; shuffling only the 15 high-frequency
   attested Spanish letters over 22 tokens is intentionally stringent because rare letters are excluded).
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
    assert len(us) == 23 and us[5] == "95"
    pre_toks = us[:5]       # manan (5 mapped tokens)
    tail_toks = us[6:]      # estarasnfrancisco (17 mapped tokens)

    def score_runs(mp, runs):
        tot_lp, tot_n = 0.0, 0
        for r in runs:
            seg = "".join(mp[u] for u in r)
            arr = model.encode(lm.norm(seg, "modern", spaces=False))
            if len(arr) >= 4:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr)
        return tot_lp / tot_n

    # 1. Exhaustive 26 x 26 = 676 (Row 1 start, Row 2 start) search
    for label, runs in [
        ("Exhaustive 676 (Row1, Row2) on 22 mapped tokens", [pre_toks, tail_toks]),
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

    # 2. 5,000-trial random-key null (2 independent random 26-letter permutations for Row 1 and Row 2)
    for label, runs, seed in [
        ("5,000-trial random 2-row key null on 22 mapped tokens", [pre_toks, tail_toks], 19160121),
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
            mp = {}
            for u in used:
                n = int(u)
                mp[u] = r1[n - 1] if n <= 26 else r2[n - 27]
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

    # 3. 5,000-trial within-multiset permutation test (informational)
    used = sorted({u for r in [pre_toks, tail_toks] for u in r})
    mp_real = {u: decode.fold(K[u]) for u in used}
    real_sc = score_runs(mp_real, [pre_toks, tail_toks])
    rng = random.Random(19160123)
    base_vals = [mp_real[u] for u in used]
    nulls = []
    exceed = 0
    for _ in range(5000):
        vs = list(base_vals); rng.shuffle(vs)
        sc = score_runs(dict(zip(used, vs)), [pre_toks, tail_toks])
        nulls.append(sc)
        if sc >= real_sc:
            exceed += 1
    mean = sum(nulls) / 5000.0
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / 5000.0)
    z = (real_sc - mean) / sd
    print("5,000-trial attested-multiset shuffle (informational, 15 high-freq types):")
    print("  real=%.6f  null_mean=%.6f  null_sd=%.6f  z=%.2f  exceedances=%d/5000  p=%.6f" % (
        real_sc, mean, sd, z, exceed, (exceed + 1) / 5001.0
    ))


if __name__ == "__main__":
    main()
