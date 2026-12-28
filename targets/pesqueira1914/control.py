"""Exact 6! = 720 column-permutation null control for pesqueira1914 (catalogue #13045).

Scores the recovered 6-column transposition key (3, 0, 1, 2, 5, 4) against all 719 other
column permutations on all 13 blocks using the es-modern character 4-gram LM.
"""
import sys, math, itertools, pathlib

HERE = pathlib.Path(__file__).resolve().parent
KEY_PERM = (3, 0, 1, 2, 5, 4)


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    vm = pathlib.Path(r"C:\Users\agp1p\.gemini\antigravity\brain\71da382a-6e97-411a-9c21-a5a36d18b095\scratch\val_mirror")
    if (vm / "lang" / "lm.py").exists():
        return vm
    return None


def load_blocks():
    blocks = []
    for ln in (HERE / "ciphertext.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        bid, ct = ln.split("\t", 1)
        cols = ct.split()
        if bid == "OCT29_B2":
            cols = [cols[0], cols[1] + "_", cols[2] + "_", cols[3], cols[4], cols[5]]
        blocks.append((bid, cols))
    return blocks


def main():
    root = find_repo_root()
    if root is None:
        print("ERROR: lang/lm.py not found", file=sys.stderr)
        sys.exit(1)
    sys.path.insert(0, str(root))
    from lang import lm

    model = lm.load("es-modern", order=4, spaces=False)
    blocks = load_blocks()

    def score_perm(perm):
        tot_lp, tot_n = 0.0, 0
        for _, cols in blocks:
            mx = max(len(c) for c in cols)
            pt = "".join(cols[j][r] for r in range(mx) for j in perm if r < len(cols[j]) and cols[j][r] != "_")
            arr = model.encode(lm.norm(pt, "modern", spaces=False))
            if len(arr) >= 4:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr)
        return tot_lp / tot_n

    real_score = score_perm(KEY_PERM)
    nulls = []
    exceed = 0
    for perm in itertools.permutations(range(6)):
        if perm == KEY_PERM:
            continue
        sc = score_perm(perm)
        nulls.append(sc)
        if sc >= real_score:
            exceed += 1
    mean = sum(nulls) / len(nulls)
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / len(nulls))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (len(nulls) + 1)
    print(f"pesqueira1914 exact 6! control (es-modern 4-gram, n={len(nulls)} other perms):")
    print(f"  real={real_score:.6f}  null_mean={mean:.6f}  null_sd={sd:.6f}  max={max(nulls):.6f}")
    print(f"  z={z:.2f}  exceedances={exceed}/{len(nulls)}  p={p:.6f}")
    assert z >= 5.0 and exceed == 0, f"Control failed: z={z:.2f}, exceed={exceed}"


if __name__ == "__main__":
    main()
