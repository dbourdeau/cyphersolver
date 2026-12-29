"""Statistical permutation null controls for zuniga1910 (Folio 4786).

Runs two 5,000-trial random key permutation controls on the es-modern character 4-gram LM (no spaces):
  1. Full key control: all 41 distinct two-digit codes occurring in bare Folio 4786 (109 tokens,
     24 cipher words, 0 holes).
  2. Strictly witness-only held-out control: only the 37 distinct codes (101 tokens) whose letter
     values come exclusively from the period-glossed sibling witnesses (Folios 4660-4661 and 5080;
     23 letters across the three-tens row partition, zero parameters fitted to Folio 4786),
     splitting runs at the 8 non-witness tokens (66=f, 29/59=j, 99=z) so no n-gram crosses a gap.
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
    import derive_key

    model = lm.load("es-modern", order=4, spaces=False)
    K = decode.key()

    # 1. Full 109-token / 41-type key control (preserving clear-text boundaries)
    runs = [p.split() for c, p in decode.segments() if not c]
    full_keys = sorted({t for r in runs for t in r})
    full_mp = {k: decode.fold(K[k]) for k in full_keys}
    run_permutation_control("zuniga1910 full-key control", runs, full_mp, model, lm, seed=19101121)

    # 2. Strictly witness-only held-out 101-token / 37-type control (zero parameters fit to Folio 4786)
    _, w_pairs = derive_key.load_witness_data()
    w_letters = {ch for _, _, ch, ok in w_pairs if ok}
    witness_only_keys = {k for k, v in K.items() if v in w_letters}
    witness_subruns = []
    for r in runs:
        cur = []
        for t in r:
            if t in witness_only_keys:
                cur.append(t)
            else:
                if cur:
                    witness_subruns.append(cur)
                    cur = []
        if cur:
            witness_subruns.append(cur)

    wit_tokens = sum(len(r) for r in witness_subruns)
    wit_used = sorted({t for r in witness_subruns for t in r})
    assert wit_tokens == 101, f"Expected 101 witness-only tokens, got {wit_tokens}"
    assert len(wit_used) == 37, f"Expected 37 witness-only types, got {len(wit_used)}"
    wit_mp = {k: decode.fold(K[k]) for k in wit_used}
    run_permutation_control("zuniga1910 witness-only held-out control", witness_subruns, wit_mp, model, lm, seed=19101120)


if __name__ == "__main__":
    main()
