"""Statistical permutation null control for valdes1916 (Clave No 11).

Tests the 28 attested entries of key.tsv against 5,000 random permutations on the es-modern
character 4-gram LM (no spaces), scoring only the 12 straight-read words (61 tokens; hole
word [l]iquidar excluded). Also tests the stricter 11-word image-alone set (59 tokens,
excluding doubtful 73/13 in 'no').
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

    runs = []
    cur = []
    for w in decode.words():
        if w["status"] == "read":
            cur.extend(w["cipher"].split())
        else:
            if cur:
                runs.append(cur)
                cur = []
    if cur:
        runs.append(cur)

    def run_check(label, run_list, seed):
        used_keys = sorted({t for r in run_list for t in r})
        mp = {k: decode.fold(K[k]) for k in used_keys}

        def score_map(m):
            tot_lp, tot_n = 0.0, 0
            for r in run_list:
                seg = "".join(m[t] for t in r)
                arr = model.encode(lm.norm(seg, "modern", spaces=False))
                if len(arr) >= 4:
                    tot_lp += float(model.score_idx(arr))
                    tot_n += len(arr)
            return tot_lp / tot_n

        real_score = score_map(mp)
        rng = random.Random(seed)
        n_trials = 5000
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
        print(f"valdes1916 {label} (es-modern 4-gram, n={n_trials}, tokens={sum(len(r) for r in run_list)}, types={len(used_keys)}):")
        print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
        print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
        assert z >= 5.0 and exceed == 0, f"Control failed ({label}): z={z:.2f}, exceed={exceed}"

    run_check("12-word main", runs, 19161206)

    runs_img, cur_img = [], []
    for w in decode.words():
        if w["status"] == "read" and "doubtful" not in (w.get("note") or "").lower():
            cur_img.extend(w["cipher"].split())
        else:
            if cur_img:
                runs_img.append(cur_img)
                cur_img = []
    if cur_img:
        runs_img.append(cur_img)
    run_check("11-word image-alone", runs_img, 19161207)


if __name__ == "__main__":
    main()
