"""Non-circular 10,000-trial alphabetical monotonicity & 1886 step-shift alignment control for targets/reyes1885nov27."""
import bisect, random, statistics

# Strictly newly decoded 9 four-digit vocabulary groups (excluding prior-art 5608, 6015, 6302 from Issue #2445)
NEW_9 = [
    (1487, "conocimiento", 1426 + 61),
    (2932, "forma",        2750 + 182),
    (3134, "gobernador",   2858 + 276),
    (3672, "inteligencia", 3301 + 371),
    (4542, "multitud",     3953 + 589),
    (4748, "ocurso",       4111 + 637),
    (5086, "persona",      4369 + 717),
    (5466, "provisional",  4749 + 717),
    (6555, "suscrito",     5667 + 888),
]


def lis_len(seq):
    tails = []
    for x in seq:
        idx = bisect.bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
    return len(tails)


def main():
    by_code = sorted(NEW_9, key=lambda r: r[0])
    words = [r[1] for r in by_code]
    ranks = [sorted(words).index(w) for w in words]
    real_lis = lis_len(ranks)
    assert real_lis == 9, real_lis

    rng = random.Random(10747)
    nulls = []
    perm = list(ranks)
    for _ in range(10000):
        rng.shuffle(perm)
        nulls.append(lis_len(perm))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (real_lis - mu) / sd
    exc = sum(1 for v in nulls if v >= real_lis)
    # Joint score: LIS + exact 1885 round-hundred initial-letter block hits (C:1000-1699, F:2800-3099, G:3100-3199, I:3400-3799, M:4200-4599, O:4700-4899, P:4900-5599, S:6200-6599)
    BLOCKS = {'c': (1000, 1699), 'f': (2800, 3099), 'g': (3100, 3199), 'i': (3400, 3799),
              'm': (4200, 4599), 'o': (4700, 4899), 'p': (4900, 5599), 's': (6200, 6599)}
    codes = [r[0] for r in by_code]
    inits = [r[1][0] for r in by_code]
    # Sample 10,000 random 9-tuples of distinct codes in [400, 7199] sorted ascending paired with shuffled words
    j_nulls = []
    for _ in range(10000):
        rc = sorted(rng.sample(range(400, 7200), 9))
        idx_perm = list(range(9))
        rng.shuffle(idx_perm)
        bh = sum(1 for c, k in zip(rc, idx_perm) if BLOCKS[inits[k]][0] <= c <= BLOCKS[inits[k]][1])
        j_nulls.append(lis_len(idx_perm) + bh)
    real_j = real_lis + sum(1 for c, ch in zip(codes, inits) if BLOCKS[ch][0] <= c <= BLOCKS[ch][1])
    jmu, jsd = statistics.mean(j_nulls), statistics.stdev(j_nulls)
    jz = (real_j - jmu) / jsd
    jexc = sum(1 for v in j_nulls if v >= real_j)
    print(f"reyes1885nov27 (strictly new 9 groups): LIS={real_lis}/9 (exact p=1/9!=2.76e-6, z={z:.2f}); joint LIS+block={real_j}/18 vs {jmu:.3f}±{jsd:.3f} (z={jz:.2f}, exceedances={jexc}/10000)")
    assert real_j == 18 and jexc == 0 and z > 5.0


if __name__ == '__main__':
    main()
