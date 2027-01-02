"""Non-circular statistical control for nevers1593_gesvres (#13195, BnF fr. 3985, f. 89v).

Uses Cyphersolver's official period language model (`lang/lm.py`, `fr-1600-letters`,
order 4, no spaces). Zero target words, zero NOTES.md reads, zero hardcoded user paths.

Tests N=5,000 random permutations of the assigned cipher values (seed 42) across:
  1. Full 86 tokens, strict unmodified NeversTurenne.png (blot = ?).
  2. 40 strictly legible confirmed letter tokens inside coherent words (blot = ?).
  3. 41 confirmed letter tokens inside coherent words (imputing blot = a in chateauneuf).

Usage:
  python control.py [path_to_repo_lang_dir]
"""
import csv
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
N_TRIALS = 5000
SEED = 42

# 40 strictly legible confirmed token indices (1-based) in coherent words (chate_uneuf, de orlean est, de, et se nome la bare il a)
CONFIRMED_40 = (
    list(range(11, 16))      # chate (11..15)
    + list(range(17, 22))    # uneuf (17..21)
    + list(range(40, 51))    # de orlean est (40..50)
    + [54, 55]               # de (54..55)
    + list(range(63, 80))    # et se nome la bare il a (63..79)
)
assert len(CONFIRMED_40) == 40
CONFIRMED_41 = sorted(CONFIRMED_40 + [16])


def find_lang_dir(cli_arg=None) -> pathlib.Path:
    if cli_arg:
        p = pathlib.Path(cli_arg)
        if (p / "lm.py").exists():
            return p
    candidates = [
        HERE.parents[1] / "lang",
    ]
    for c in candidates:
        if (c / "lm.py").exists():
            return c
    raise FileNotFoundError("Could not find Cyphersolver lang/lm.py; pass lang dir path as argv[1].")


def load_data():
    seq = []
    for line in (HERE / "transcription" / "nevers1593_gesvres.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("=="):
            continue
        seq.extend(s.split()[1:])
    assert len(seq) == 86
    turenne = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            turenne[row["cipher"]] = row["turenne_val"]
    return seq, turenne


def score_indices(lm, seq, val_map, idxs):
    # Break on unknown/null/empty tokens OR non-contiguous positions so 4-grams never cross gaps
    order = getattr(lm, "order", 4)
    segs = []
    cur = []
    prev = None
    for i in idxs:
        if prev is not None and i != prev + 1:
            if len(cur) >= order:
                segs.append("".join(cur))
            cur = []
        v = val_map.get(seq[i - 1], "")
        if len(v) == 1 and v.isalpha():
            cur.append(v.lower())
        else:
            if len(cur) >= order:
                segs.append("".join(cur))
            cur = []
        prev = i
    if len(cur) >= order:
        segs.append("".join(cur))
    total_lp = 0.0
    total_ng = 0
    for s in segs:
        lp, k = lm_score_seg(lm, s)
        total_lp += lp
        total_ng += k
    return total_lp / total_ng if total_ng else -99.0, total_ng


def lm_score_seg(lm, text):
    order = getattr(lm, "order", 4)
    idx = lm.encode(text)
    cnt = max(0, len(idx) - order + 1)
    if cnt == 0:
        return 0.0, 0
    return float(lm.per_char(text)) * cnt, cnt


def run_test(lm, label, seq, base_map, idxs):
    real, ng = score_indices(lm, seq, base_map, idxs)
    assigned_keys = [k for k in sorted(set(seq[i - 1] for i in idxs)) if len(base_map.get(k, "")) == 1 and base_map[k].isalpha()]
    vals = [base_map[k] for k in assigned_keys]
    rng = random.Random(SEED)
    nulls = []
    exceed = 0
    for _ in range(N_TRIALS):
        shuf = vals[:]
        rng.shuffle(shuf)
        pm = dict(base_map)
        for k, v in zip(assigned_keys, shuf):
            pm[k] = v
        sc, _ = score_indices(lm, seq, pm, idxs)
        nulls.append(sc)
        if sc >= real:
            exceed += 1
    mu = statistics.mean(nulls)
    sd = statistics.pstdev(nulls)
    z = (real - mu) / sd
    p = (exceed + 1) / (N_TRIALS + 1) if exceed == 0 else exceed / N_TRIALS
    print(f"\n{label}:")
    print(f"  tokens={len(idxs)}, letter_types={len(assigned_keys)}, 4-grams={ng}")
    print(f"  real={real:.4f} vs null {mu:.4f} +/- {sd:.4f} (max={max(nulls):.4f}, Z={z:+.2f}, exceed={exceed}/{N_TRIALS}, p={p:.5f})")
    return z, p, exceed


def main():
    lang_dir = find_lang_dir(sys.argv[1] if len(sys.argv) > 1 else None)
    sys.path.insert(0, str(lang_dir.parent))
    from lang import lm as lm_mod  # official Cyphersolver lang/lm.py
    model = lm_mod.load("fr-1600-letters", order=4, spaces=False)
    seq, turenne = load_data()
    print(f"Loaded official fr-1600-letters model from {lang_dir}; N_TRIALS={N_TRIALS}, seed={SEED}")
    print("Note: Turenne-Nevers table values used unmodified (zero target words, zero NOTES.md reads).")

    strict_map = dict(turenne)
    strict_map["blot"] = ""
    blot_map = dict(turenne)
    blot_map["blot"] = "a"

    z1, p1, _ = run_test(model, "1) Full 86 tokens, strict unmodified NeversTurenne.png (blot=?)", seq, strict_map, list(range(1, 87)))
    z2, p2, _ = run_test(model, "2) 40 strictly legible confirmed letter tokens (blot=?)", seq, strict_map, CONFIRMED_40)
    z3, p3, _ = run_test(model, "3) 41 confirmed letter tokens (blot=a in chateauneuf)", seq, blot_map, CONFIRMED_41)

    ok = (z1 >= 3.0 and p1 <= 0.001) and (z2 >= 3.0 and p2 <= 0.001) and (z3 >= 3.0 and p3 <= 0.001)
    print("\nOVERALL CONTROL:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
