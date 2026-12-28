"""Statistical permutation null control for lopezmanzano1916 (catalogue #13044, Clave 43).

Tests the recovered homophonic+syllabic number key (53 mapped codes in key.tsv) against
5,000 random length-preserving permutations of its values using the es-modern 4-gram LM.
"""
import sys, math, random, pathlib, collections

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    vm = pathlib.Path(r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\val_mirror")
    if (vm / "lang" / "lm.py").exists():
        return vm
    return None


def load_data():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            mp[parts[0].strip()] = parts[1].strip()
    runs = []
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        _, ct = ln.split("\t", 1)
        runs.append(ct.split())
    return mp, runs


def main():
    root = find_repo_root()
    if root is None:
        print("ERROR: lang/lm.py not found", file=sys.stderr)
        sys.exit(1)
    sys.path.insert(0, str(root))
    from lang import lm

    model = lm.load("es-modern", order=4, spaces=False)
    mp, runs = load_data()

    def score_map(m):
        tot_lp, tot_n = 0.0, 0
        for r in runs:
            seg = "".join(m[t] for t in r if t in m)
            arr = model.encode(lm.norm(seg, "modern", spaces=False))
            if len(arr) >= 4:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr)
        return tot_lp / tot_n if tot_n else -99.0

    real_score = score_map(mp)
    # Length-preserving permutation (1-letter codes permuted among 1-letter codes; 3-letter among 3-letter)
    by_len = collections.defaultdict(list)
    for k, v in mp.items():
        by_len[len(v)].append(k)
    rng = random.Random(19160216)
    n_trials = 5000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm_mp = {}
        for L, ks in by_len.items():
            vs = [mp[k] for k in ks]
            rng.shuffle(vs)
            for k, v in zip(ks, vs):
                perm_mp[k] = v
        sc = score_map(perm_mp)
        nulls.append(sc)
        if sc >= real_score:
            exceed += 1
    mean = sum(nulls) / n_trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (n_trials + 1)
    print(f"lopezmanzano1916 control (es-modern 4-gram, n={n_trials}):")
    print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
    print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
    assert z >= 5.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
