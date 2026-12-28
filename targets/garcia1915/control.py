"""Statistical permutation null control for garcia1915 (catalogue #13001).

Tests the recovered monoalphabetic substitution key (key.tsv) against 5,000 random
permutations of its plaintext letter assignments using a Spanish character 4-gram LM.
"""
import sys, math, random, pathlib, gzip, json

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    # Fallback to val_mirror during staging
    vm = pathlib.Path(r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\val_mirror")
    if (vm / "lang" / "lm.py").exists():
        return vm
    return None


def load_data():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and parts[0].strip():
            c, p = parts[0].strip(), parts[1].strip()
            if p != "-":
                mp[c] = p
    runs = []
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        _, ct = ln.split("\t", 1)
        runs.append(ct.replace(" ", ""))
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
            segs = []
            cur = []
            for ch in r:
                if ch in m:
                    cur.append(m[ch])
                else:
                    if cur:
                        segs.append("".join(cur))
                        cur = []
            if cur:
                segs.append("".join(cur))
            for seg in segs:
                arr = model.encode(lm.norm(seg, "modern", spaces=False))
                if len(arr) >= 4:
                    tot_lp += float(model.score_idx(arr))
                    tot_n += len(arr)
        return tot_lp / tot_n if tot_n else -99.0

    real_score = score_map(mp)
    keys = list(mp.keys())
    vals = [mp[k] for k in keys]
    rng = random.Random(19150513)
    n_trials = 5000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm = list(vals)
        rng.shuffle(perm)
        sc = score_map(dict(zip(keys, perm)))
        nulls.append(sc)
        if sc >= real_score:
            exceed += 1
    mean = sum(nulls) / n_trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (n_trials + 1)
    print(f"garcia1915 control (es-modern 4-gram, n={n_trials}):")
    print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
    print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
    assert z >= 5.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
