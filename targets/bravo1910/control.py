"""Statistical permutation null control for bravo1910 (3 bare outgoing telegrams).

Because 100.0% of the 219 cipher groups across all 3 bare telegrams (Folios 1665, 2331,
and 3599) are covered by the 27 Spanish letters reconstructed exclusively from the 11
transcribed contemporary pencil-glossed sibling witnesses (zero parameters fitted to any
bare target), the 5,000-trial random key permutation control on the es-modern character
4-gram LM (without spaces) is simultaneously a full-key control and a strictly witness-only
held-out test.
"""
import math, pathlib, random, sys

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    return None


def run_permutation_control(label, subruns, mp, model, lm_mod, seed, n_trials=5000):
    used_keys = sorted({t for r in subruns for t in r})
    total_tokens = sum(len(r) for r in subruns)
    scored_tokens = sum(len(r) for r in subruns if len(r) >= 4)

    def score_map(m):
        tot_lp, tot_n = 0.0, 0
        for r in subruns:
            seg = "".join(m[t] for t in r)
            arr = model.encode(lm_mod.norm(seg, "modern", spaces=False))
            if len(arr) >= model.order:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr) - (model.order - 1)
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
    print(f"{label} (es-modern 4-gram, n={n_trials}, tokens={total_tokens}, scored={scored_tokens}, types={len(used_keys)}):")
    print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
    print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
    assert z >= 5.0 and exceed == 0, f"{label} failed: z={z:.2f}, exceed={exceed}"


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
    raw_runs = [p.split() for doc in decode.DOCS for c, p in decode.segments(doc) if not c]
    used_keys = sorted({t for r in raw_runs for t in r})
    mp = {k: decode.fold(K[k]) for k in used_keys}
    run_permutation_control("bravo1910 strictly witness-only held-out control", raw_runs, mp, model, lm, seed=19100921)


if __name__ == "__main__":
    main()
