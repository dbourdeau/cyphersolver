"""Non-circular 10,000-trial alphabetical order control for targets/chousal1886 (Catalogue 10777)."""
import bisect, random, statistics

# 9 four-digit vocabulary codes in DLI.4.629.1 in numeric order
VOCAB_9 = [
    (1054, "caracter"),
    (1646, "de"),
    (1700, "del"),
    (2003, "diariamente"),
    (3929, "motin"),
    (4045, "noticia"),
    (4794, "que"),
    (5743, "tener"),
    (5848, "tomar"),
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
    words = [w for _, w in sorted(VOCAB_9)]
    ranks = [sorted(words).index(w) for w in words]
    real_lis = lis_len(ranks)
    assert real_lis == 9

    rng = random.Random(10777)
    nulls = []
    perm = list(ranks)
    for _ in range(10000):
        rng.shuffle(perm)
        nulls.append(lis_len(perm))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (real_lis - mu) / sd
    exc = sum(1 for v in nulls if v >= real_lis)
    # Joint score with verified 1886 initial-letter ranges from external 104-telegram corpus (excluding 627.1)
    BLOCKS86 = {'c': (939, 1645), 'd': (1646, 2164), 'm': (3611, 3973), 'n': (3974, 4062), 'q': (4794, 4818), 't': (5687, 6000)}
    codes = [c for c, _ in sorted(VOCAB_9)]
    inits = [w[0] for _, w in sorted(VOCAB_9)]
    j_nulls = []
    for _ in range(10000):
        rc = sorted(rng.sample(range(448, 6300), 9))
        idx_perm = list(range(9))
        rng.shuffle(idx_perm)
        bh = sum(1 for c, k in zip(rc, idx_perm) if BLOCKS86[inits[k]][0] <= c <= BLOCKS86[inits[k]][1])
        j_nulls.append(lis_len(idx_perm) + bh)
    real_j = real_lis + sum(1 for c, ch in zip(codes, inits) if BLOCKS86[ch][0] <= c <= BLOCKS86[ch][1])
    jmu, jsd = statistics.mean(j_nulls), statistics.stdev(j_nulls)
    jz = (real_j - jmu) / jsd
    jexc = sum(1 for v in j_nulls if v >= real_j)
    print(f"chousal1886 (9 vocabulary codes): LIS={real_lis}/9 (exact p=1/9!=2.76e-6, z={z:.2f}); joint LIS+block={real_j}/18 vs {jmu:.3f}±{jsd:.3f} (z={jz:.2f}, exceedances={jexc}/10000)")
    assert real_j == 18 and jexc == 0 and z > 5.0


if __name__ == '__main__':
    main()
