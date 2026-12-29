"""Statistical permutation null control for villarreal1914.

Tests the 43 attested entries of key.tsv against 5,000 length-preserving random permutations
on the es-modern character 4-gram LM (no spaces), scoring only the 33 straight-read words
(152 cipher tokens; all 6 hole words excluded).
"""
import collections, math, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent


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
    # Build runs of consecutive read words (split at holes and clear words)
    read_tokens = []
    cur = []
    for w in decode.words():
        if w["status"] == "read":
            cur.extend(w["cipher"].split())
        else:
            if cur:
                read_tokens.append(cur)
                cur = []
    if cur:
        read_tokens.append(cur)

    used_keys = sorted({t for r in read_tokens for t in r})
    mp = {k: decode.fold(K[k]) for k in used_keys}

    def score_map(m):
        tot_lp, tot_n = 0.0, 0
        for r in read_tokens:
            seg = "".join(m[t] for t in r)
            arr = model.encode(lm.norm(seg, "modern", spaces=False))
            if len(arr) >= 4:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr)
        return tot_lp / tot_n

    real_score = score_map(mp)
    by_len = collections.defaultdict(list)
    for k, v in mp.items():
        by_len[len(v)].append(k)

    rng = random.Random(19141214)
    n_trials = 5000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm = {}
        for L, ks in by_len.items():
            vs = [mp[k] for k in ks]
            rng.shuffle(vs)
            for k, v in zip(ks, vs):
                perm[k] = v
        sc = score_map(perm)
        nulls.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = sum(nulls) / n_trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (n_trials + 1)
    print(f"villarreal1914 control (es-modern 4-gram, n={n_trials}, tokens={sum(len(r) for r in read_tokens)}, types={len(used_keys)}):")
    print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
    print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
    assert z >= 5.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
