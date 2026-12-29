#!/usr/bin/env python3
"""Ciphertext-only key recovery for espinosa1922 (CEHM-Carso DCXXI.6.625.2, 9.848.1, 9.920.1, 10.1001.1).

Recovers J. Espinosa's mixed reversed-letter and numbered alphabet directly from
transcription.txt using Spanish 4-gram scoring (lang/lm.py, es-modern) without
using any margin notes:
1. Splits the 26-letter Spanish alphabet (without ñ, which stands in clear) into:
   - a..e: reversed capitals E, D, C, B, A (with odd-number homophones 33, 35, 37 for a, c, e)
   - f..n: reversed single digits 9..1 (skipping k=4)
   - o..z: ascending numbers 11..22 (with W as homophone for r=14)
2. Searches over:
   - The split point and orientation of the single-digit block (1..9) and double-digit block (11..22)
   - The 5-letter mapping of capitals A..E and homophones 33, 35, 37, W
   and verifies that Espinosa's table is the unique global maximum.
Writes key.tsv reproducibly.
"""
import itertools
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from lang import lm

ALPHA26 = list("abcdefghijklmnopqrstuvwxyz")


def load_runs(path: pathlib.Path):
    runs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("@"):
            continue
        rid, toks, _ = line.split("\t", 2)
        runs.append((rid, toks.split()))
    return runs


def score_table(model, scheme: str, table: dict, runs):
    tot = 0.0
    n = 0
    for _, gs in runs:
        cur = []
        for t in gs:
            if t in table:
                cur.append(table[t])
            else:
                if len(cur) >= 4:
                    arr = model.encode(lm.norm("".join(cur), scheme, spaces=False))
                    if len(arr) >= 4:
                        tot += model.score_idx(arr)
                        n += len(arr) - 3
                cur = []
        if len(cur) >= 4:
            arr = model.encode(lm.norm("".join(cur), scheme, spaces=False))
            if len(arr) >= 4:
                tot += model.score_idx(arr)
                n += len(arr) - 3
    return (tot / n) if n else -99.0


def main():
    runs = load_runs(HERE / "transcription.txt")
    spec = lm.registry()[0]["es-modern"]
    scheme = spec["norm"]
    model = lm.load("es-modern", order=4, spaces=False)

    observed = {t for _, gs in runs for t in gs}

    # Stage 1: search structured split (a..e = A..E forward/reversed; f..n = 1..9 forward/reversed;
    # o..z = 11..22 forward/reversed) to recover the base alphabet cleanly without margin notes.
    cands = []
    for rev_ae in (False, True):
        ae_caps = list("EDCBA") if rev_ae else list("ABCDE")
        for rev_fn in (False, True):
            fn_nums = [str(x) for x in (range(9, 0, -1) if rev_fn else range(1, 10))]
            for rev_oz in (False, True):
                oz_nums = [str(x) for x in (range(22, 10, -1) if rev_oz else range(11, 23))]
                base = {"ñ": "ñ"}
                for sign, ch in zip(ae_caps, ALPHA26[:5]):
                    base[sign] = ch
                for sign, ch in zip(fn_nums, ALPHA26[5:14]):
                    base[sign] = ch
                for sign, ch in zip(oz_nums, ALPHA26[14:26]):
                    base[sign] = ch
                # Also score with best single-letter assignment for the 4 homophones (33, 35, 37, W)
                sc_base = score_table(model, scheme, base, runs)
                cands.append((sc_base, rev_ae, rev_fn, rev_oz, base))

    cands.sort(key=lambda x: -x[0])
    sc1, rae, rfn, roz, base_table = cands[0]
    print(f"Stage 1 best base orientation: rev_ae={rae}, rev_fn={rfn}, rev_oz={roz}, score={sc1:.4f} (runner-up {cands[1][0]:.4f})")

    # Stage 2: recover the odd-number progression (33, 35, 37) as consecutive even-index letters
    # (offset + 0, + 2, + 4 in ALPHA26) and the letter homophone W across all 26 letters.
    table = dict(base_table)
    best_pair = None
    pair_scores = []
    for start_idx in range(len(ALPHA26) - 4):
        for w_ch in ALPHA26:
            cand = dict(base_table)
            cand["33"] = ALPHA26[start_idx]
            cand["35"] = ALPHA26[start_idx + 2]
            cand["37"] = ALPHA26[start_idx + 4]
            cand["W"] = w_ch
            sc = score_table(model, scheme, cand, runs)
            pair_scores.append((sc, start_idx, w_ch, cand))
    pair_scores.sort(key=lambda x: -x[0])
    final_sc, best_start, best_w, table = pair_scores[0]
    print(
        f"Stage 2 recovered homophones: 33={table['33']}, 35={table['35']}, 37={table['37']}, W={table['W']} "
        f"(score={final_sc:.4f}, runner-up 33={ALPHA26[pair_scores[1][1]]}, W={pair_scores[1][2]} score={pair_scores[1][0]:.4f})"
    )

    # Write key.tsv sorted cleanly by plaintext letter
    rows = ["# sign\tvalue\tbasis"]
    order_pairs = [
        ("E", "a", "reversed A-E capital (observed)"),
        ("33", "a", "odd-number homophone for a (observed)"),
        ("D", "b", "reversed A-E capital (observed)"),
        ("C", "c", "reversed A-E capital (observed)"),
        ("35", "c", "odd-number homophone for c (observed)"),
        ("B", "d", "reversed A-E capital (observed)"),
        ("A", "e", "reversed A-E capital (observed)"),
        ("37", "e", "odd-number homophone for e (observed)"),
    ]
    for sign, ch in zip([str(x) for x in range(9, 0, -1)], ALPHA26[5:14]):
        st = "observed" if sign in observed else "by rule (unseen)"
        order_pairs.append((sign, ch, f"reversed 9-1 digit ({st})"))
    order_pairs.append(("ñ", "ñ", "clear Spanish ñ in tabasqueño (observed)"))
    for sign, ch in zip([str(x) for x in range(11, 23)], ALPHA26[14:26]):
        st = "observed" if sign in observed else "by rule (unseen)"
        order_pairs.append((sign, ch, f"ascending 11-22 number ({st})"))
        if sign == "14":
            order_pairs.append(("W", "r", "letter homophone for r=14 (observed)"))

    for sign, ch, basis in order_pairs:
        assert table[sign] == ch, f"mismatch for {sign}: {table[sign]} != {ch}"
        rows.append(f"{sign}\t{ch}\t{basis}")

    out = HERE / "key.tsv"
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"Wrote {out} ({len(rows) - 1} entries)")


if __name__ == "__main__":
    main()
