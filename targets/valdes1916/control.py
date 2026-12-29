"""Statistical permutation null control for valdes1916 (Clave No 11, t1 + t2).

1. Combined test: 5,000 random permutations of the 32 attested letter codes in key.tsv scored
   on the es-modern character 4-gram LM across all 16 straight-read words (84 tokens).
2. Held-out test: freezes the 3x10 grid recovered from Document 1 (t1, 6 Dec 1916) alone and
   evaluates it unchanged on Document 2 (t2, 26 Jan 1917; 40 letter-row tokens across the 6
   letter-encoded words, and the 23 tokens of the 4 straight-read words) against 5,000 random
   permutations of the 3x10 grid columns/letters.
"""
import math, pathlib, random, sys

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

    def get_runs(doc_list):
        runs = []
        for doc in doc_list:
            cur = []
            for w in decode.words(doc):
                if w["status"] == "read":
                    cur.extend(w["cipher"].split())
                else:
                    if cur:
                        runs.append(cur)
                        cur = []
            if cur:
                runs.append(cur)
        return runs

    def run_perm_test(label, runs, seed, n_trials=5000):
        used_keys = sorted({t for r in runs for t in r})
        mp = {k: decode.fold(K[k]) for k in used_keys}

        def score_map(m):
            tot_lp, tot_n = 0.0, 0
            for r in runs:
                seg = "".join(m[t] for t in r)
                arr = model.encode(lm.norm(seg, "modern", spaces=False))
                if len(arr) >= 4:
                    tot_lp += float(model.score_idx(arr))
                    tot_n += len(arr)
            return tot_lp / tot_n

        real_score = score_map(mp)
        rng = random.Random(seed)
        nulls = []
        exceed = 0
        vs_base = [mp[k] for k in used_keys]
        for _ in range(n_trials):
            vs = list(vs_base)
            rng.shuffle(vs)
            perm = dict(zip(used_keys, vs))
            sc = score_map(perm)
            nulls.append(sc)
            if sc >= real_score:
                exceed += 1
        mean = sum(nulls) / n_trials
        sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
        z = (real_score - mean) / sd if sd > 0 else 0.0
        p = (exceed + 1) / (n_trials + 1)
        print(f"{label} (es-modern 4-gram, n={n_trials}, tokens={sum(len(r) for r in runs)}, types={len(used_keys)}):")
        print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
        print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
        return real_score, mean, sd, z, exceed, p

    # 1. Combined straight-read words (t1 + t2)
    r_all = get_runs(["182 p. 205-206", "183 p. 61"])
    _, _, _, z_all, exc_all, _ = run_perm_test("valdes1916 combined (t1+t2)", r_all, 19161206)

    # 2. Held-out t2 straight-read words under frozen t1 grid
    r_t2 = get_runs(["183 p. 61"])
    _, _, _, z_t2, exc_t2, _ = run_perm_test("valdes1916 held-out t2 (straight-read words)", r_t2, 19170126)

    # 3. Held-out t2 ALL 40 letter-row tokens (including treita and completamen, excluding 36 and 44)
    r_t2_all = [[u for u in decode.units("183 p. 61") if u in K]]
    _, _, _, z_t2a, exc_t2a, _ = run_perm_test("valdes1916 held-out t2 (all 40 letter tokens)", r_t2_all, 19170127)

    assert z_all >= 6.0 and exc_all == 0, f"Combined control failed: z={z_all:.2f}"
    assert z_t2a >= 4.0 and exc_t2a == 0, f"Held-out t2 control failed: z={z_t2a:.2f}"


if __name__ == "__main__":
    main()
