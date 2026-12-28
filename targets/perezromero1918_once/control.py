"""Statistical permutation null control for perezromero1918_once (catalogue #12996).

Tests the recovered 5 mixed alphabets ('ONCE', key.tsv) against 5,000 random independent
permutations of the 5 alphabets using the es-modern character 4-gram LM.
"""
import sys, math, random, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    vm = pathlib.Path(r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\val_mirror")
    if (vm / "lang" / "lm.py").exists():
        return vm
    return None


def main():
    root = find_repo_root()
    if root is None:
        print("ERROR: lang/lm.py not found", file=sys.stderr)
        sys.exit(1)
    sys.path.insert(0, str(root))
    from lang import lm

    model = lm.load("es-modern", order=4, spaces=False)
    alpha = "abcdefghijklmnopqrstuvwxyz"
    a2i = {c: i for i, c in enumerate(alpha)}
    m_enc = np.array([int(model.encode(c)[0]) for c in alpha], dtype=np.int32)

    # Load key.tsv into 5 arrays of length 26
    perms = [np.zeros(26, dtype=np.int32) for _ in range(5)]
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2 and ":" in parts[0]:
            kname, ch = parts[0].strip().split(":")
            r = int(kname[1:]) - 1
            perms[r][a2i[ch]] = a2i[parts[1].strip()]

    segs = []
    tot_n = 0
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        _, ph_s, ct = ln.split("\t", 2)
        ph = int(ph_s)
        arr = np.array([a2i[c] for c in ct.strip()], dtype=np.int32)
        pos = [np.arange((r - ph) % 5, len(arr), 5) for r in range(5)]
        sub = [arr[idx] for idx in pos]
        segs.append((len(arr), pos, sub))
        tot_n += len(arr)

    def score_perms(ps):
        lp = 0.0
        for n, pos, sub in segs:
            if n < 4:
                continue
            out = np.empty(n, dtype=np.int32)
            for r in range(5):
                out[pos[r]] = m_enc[ps[r][sub[r]]]
            lp += float(model.score_idx(out))
        return lp / tot_n

    real_score = score_perms(perms)
    rng = random.Random(19180918)
    n_trials = 5000
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        rand_ps = [p.copy() for p in perms]
        for p in rand_ps:
            rng.shuffle(p)
        sc = score_perms(rand_ps)
        nulls.append(sc)
        if sc >= real_score:
            exceed += 1
    mean = sum(nulls) / n_trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (n_trials + 1)
    print(f"perezromero1918_once control (es-modern 4-gram, n={n_trials}):")
    print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
    print(f"  z={z:.2f}  exceedances={exceed}/{n_trials}  p={p:.6f}")
    assert z >= 5.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
