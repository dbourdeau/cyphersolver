"""Held-out permutation control for beling_1919 (N1175, 14 June 1919) under the frozen 1917 TIRANO key.

Evaluates ../key.tsv (recovered on 23 Nov 2026 from the 17 April 1917 telegram alone) unchanged against 5,000 random
26-letter permutations on the repository's es-modern character 4-gram model (lang/lm.py):
  1. All 129 cipher letters of N1175 (including telegraph slips).
  2. The 60 letters of the straight-read cipher runs alone (excluding 2-letter 'se').
"""
import math, pathlib, random, re, sys

HERE = pathlib.Path(__file__).resolve().parent
PARENT = HERE.parent


def find_repo_root():
    for p in [HERE] + list(HERE.parents):
        if (p / "lang" / "lm.py").exists():
            return p
    return None


def load_key():
    k = {}
    for ln in (PARENT / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("cipher\t"):
            continue
        c, p = ln.split("\t")[:2]
        k[c.strip()] = p.strip().lower()
    return k


def load_ct():
    out = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        body = ln.split("\t", 1)[1]
        body = re.sub(r"\[(\w)/\w\]", r"\1", body)
        for ch in body:
            if ch.isalpha():
                out.append(ch.upper())
    return "".join(out)


def run_test(label, model, key, spans, seed, n_trials=5000):
    alph = sorted(key.keys())
    vals = [key[c] for c in alph]

    def score_map(mp):
        tot_lp, tot_n = 0.0, 0
        for s in spans:
            pt = "".join(mp[c] for c in s)
            arr = model.encode(lm.norm(pt, "modern", spaces=False))
            if len(arr) >= 4:
                tot_lp += float(model.score_idx(arr))
                tot_n += len(arr)
        return tot_lp / tot_n

    real = score_map(key)
    rng = random.Random(seed)
    nulls = []
    exceed = 0
    for _ in range(n_trials):
        perm_vals = list(vals)
        rng.shuffle(perm_vals)
        sc = score_map(dict(zip(alph, perm_vals)))
        nulls.append(sc)
        if sc >= real:
            exceed += 1
    mean = sum(nulls) / n_trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / n_trials)
    z = (real - mean) / sd if sd > 0 else 0.0
    p = (exceed + 1) / (n_trials + 1)
    n_tok = sum(len(s) for s in spans)
    n_typ = len({c for s in spans for c in s})
    print("%s (es-modern 4-gram, n=%d, tokens=%d, types=%d):" % (label, n_trials, n_tok, n_typ))
    print("  real=%.6f  null_mean=%.6f  null_sd=%.6f  max=%.6f" % (real, mean, sd, max(nulls)))
    print("  z=%.2f  exceedances=%d/%d  p=%.6f" % (z, exceed, n_trials, p))
    return real, mean, sd, z, exceed, p


def main():
    root = find_repo_root()
    if root is None:
        sys.exit("ERROR: lang/lm.py not found")
    sys.path.insert(0, str(root))
    global lm
    from lang import lm

    model = lm.load("es-modern", order=4, spaces=False)
    key = load_key()
    ct = load_ct()
    assert len(ct) == 129, "Expected 129 cipher letters, got %d" % len(ct)

    # Full 129-letter held-out telegram
    _, _, _, z_all, exc_all, _ = run_test("N1175 full held-out telegram", model, key, [ct], 19190614)

    # Straight-read runs only (10 exact words: Angeles; se; a inmediaciones; Juarez intenta; sur para atacar; informaciones)
    straight_spans = [
        ct[0:7],      # XWLPGPC -> angeles
        ct[21:35],    # XXZWFPQZXSZVWPC -> a inmediaciones
        ct[38:51],    # JBXYPIZWTPWTX -> juarez intenta
        ct[60:73],    # CBYEXYXXTXSXY -> sur para atacar
        ct[96:109],   # ZWMVYFXSZVWPC -> informaciones
    ]
    _, _, _, z_str, exc_str, _ = run_test("N1175 straight-read runs", model, key, straight_spans, 19190615)

    assert z_all >= 4.0 and exc_all == 0, "Full held-out control failed: z=%.2f" % z_all
    assert z_str >= 5.0 and exc_str == 0, "Straight-read control failed: z=%.2f" % z_str


if __name__ == "__main__":
    main()
