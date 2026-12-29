#!/usr/bin/env python3
"""Ciphertext-only key recovery for seavell1923/letter_1922-01-27 (CEHM-Carso DCXXI.4.345.2).

Searches over:
1. All shifts A = s (1..40) of the 27-letter Spanish alphabet (with k, ñ, w)
   with optional reversed-r single-digit homophones (r-1 .. 0 for the first r letters, r in 0..10),
   scoring the decoded ciphertext runs against the repository's Spanish 4-gram model (es-modern).
2. Reversed capital-letter shifts against the 27-letter Spanish alphabet (with k, ñ, w)
   for the four letter signs (H, R, Y, Q) in run R08 (matching targets/seavell1923/letters_1922).

Outputs key.tsv reproducibly from transcription.txt alone (no margin notes used).
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT))
from lang import lm

ALPHA27 = list("abcdefghijklmnñopqrstuvwxyz")
CAPS27 = list("ABCDEFGHIJKLMNÑOPQRSTUVWXYZ")


def load_runs(path: pathlib.Path):
    runs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("@"):
            continue
        rid, toks, _ = line.split("\t", 2)
        groups = [t for t in toks.split() if t != "|"]
        runs.append((rid, groups))
    return runs


def score_text(model, scheme: str, strings):
    tot = 0.0
    n = 0
    for s in strings:
        arr = model.encode(lm.norm(s, scheme, spaces=False))
        if len(arr) >= 4:
            tot += model.score_idx(arr)
            n += len(arr) - 3
    return (tot / n) if n else -99.0


def main():
    runs = load_runs(HERE / "transcription.txt")
    spec = lm.registry()[0]["es-modern"]
    scheme = spec["norm"]
    model = lm.load("es-modern", order=4, spaces=False)

    all_num_tokens = sorted({t for _, gs in runs for t in gs if t.isdigit()})
    best = None
    runner_up = None

    # Search forward shift A = s (1..40) and reversed-r single-digit prefix (r = 0..10)
    candidates = []
    for s in range(1, 41):
        base = {f"{s + i:02d}": ch for i, ch in enumerate(ALPHA27)}
        for r in range(0, 11):
            table = dict(base)
            for j in range(r):
                table[str(r - 1 - j)] = ALPHA27[j]
            # Require full coverage of all observed numeric tokens
            if not all(t in table for t in all_num_tokens):
                continue
            decoded_runs = []
            for _, gs in runs:
                cur = []
                for t in gs:
                    if t in table:
                        cur.append(table[t])
                    else:
                        if cur:
                            decoded_runs.append("".join(cur))
                            cur = []
                if cur:
                    decoded_runs.append("".join(cur))
            sc = score_text(model, scheme, decoded_runs)
            candidates.append((sc, s, r, table))

    candidates.sort(key=lambda x: -x[0])
    best = candidates[0]
    runner_up = candidates[1]
    sc_best, s_best, r_best, num_table = best
    print(f"Best numeric table: A={s_best:02d}, reversed single-digit prefix r={r_best}, score={sc_best:.4f}")
    print(f"Runner-up:          A={runner_up[1]:02d}, r={runner_up[2]}, score={runner_up[0]:.4f}")

    # Recover the four capital-letter signs (H, R, Y, Q) in R08 via reversed 27-letter Spanish alphabet shift
    r08 = [gs for rid, gs in runs if rid == "R08"][0]
    letter_cands = []
    for offset in range(27):
        lmap = {CAPS27[(offset - i) % 27]: ch for i, ch in enumerate(ALPHA27)}
        word = "".join(num_table.get(t, lmap.get(t, "?")) for t in r08)
        sc = score_text(model, scheme, [word])
        letter_cands.append((sc, offset, word, lmap))
    letter_cands.sort(key=lambda x: -x[0])
    lsc, loff, lword, lmap = letter_cands[0]
    print(f"Best reversed-letter shift for R08: offset={loff} (a={CAPS27[loff]}), R08='{lword}', score={lsc:.4f}")
    print(f"Runner-up R08:                      offset={letter_cands[1][1]}, R08='{letter_cands[1][2]}', score={letter_cands[1][0]:.4f}")

    # Build key.tsv containing all observed signs plus the complete base table
    observed = {t for _, gs in runs for t in gs}
    rows = ["# sign\tvalue\tbasis"]
    # Single-digit reversed-7 series (0..6)
    for j in range(r_best):
        sign = str(r_best - 1 - j)
        val = ALPHA27[j]
        status = "observed" if sign in observed else "by rule (unseen)"
        rows.append(f"{sign}\t{val}\treversed-7 single digit ({status})")
    # Two-digit forward series (04..30)
    for i, val in enumerate(ALPHA27):
        sign = f"{s_best + i:02d}"
        status = "observed" if sign in observed else "by rule (unseen)"
        rows.append(f"{sign}\t{val}\tforward A={s_best:02d} ({status})")
    # Four reversed-letter homophones observed in R08 (Arzobispo)
    for sign in ("H", "Q", "R", "Y"):
        rows.append(f"{sign}\t{lmap[sign]}\treversed 27-letter homophone (Z..H with Ñ) in R08 (observed)")

    out = HERE / "key.tsv"
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"Wrote {out} ({len(rows) - 1} entries)")


if __name__ == "__main__":
    main()
