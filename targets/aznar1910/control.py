"""Statistical permutation null controls for aznar1910 (2 bare outgoing telegrams).

Runs two 5,000-trial random key-permutation controls on the es-modern character 4-gram LM
(without spaces):
  1. Full key (90 bare groups, 42 types).
  2. Strictly witness-only held-out table (25 letters reconstructed exclusively from the
     3 contemporary glossed sibling telegrams Folios 1931-1932, 1959, and 2160, excluding
     target-only single-occurrence 25=j and 75=ll; 84 groups in contiguous runs >= 4, 40 types).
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
    import decode, derive_key

    model = lm.load("es-modern", order=4, spaces=False)
    K = decode.key()
    raw_runs = [p.split() for doc in decode.DOCS for c, p in decode.segments(doc) if not c]
    mp_full = {k: decode.fold(K[k]) for r in raw_runs for k in r}
    run_permutation_control("aznar1910 full-key control", raw_runs, mp_full, model, lm, seed=19100823)

    _, w_pairs = derive_key.load_witness_data()
    w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch}
    wit_subruns = []
    for r in raw_runs:
        cur = []
        for t in r:
            if K.get(t) in w_letters:
                cur.append(t)
            else:
                if len(cur) >= 4:
                    wit_subruns.append(cur)
                cur = []
        if len(cur) >= 4:
            wit_subruns.append(cur)
    mp_wit = {k: decode.fold(K[k]) for r in wit_subruns for k in r}
    run_permutation_control("aznar1910 strictly witness-only held-out control", wit_subruns, mp_wit, model, lm, seed=19100824)


if __name__ == "__main__":
    main()
