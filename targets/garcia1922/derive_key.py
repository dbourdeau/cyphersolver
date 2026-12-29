#!/usr/bin/env python3
"""Ciphertext-only key recovery for garcia1922 (CEHM-Carso DCXXI.5.485.1).

Searches all 37 shifts of the 37-place circular cipher (27-letter Spanish alphabet
with k, ñ, w, followed by 10 unused digit slots, wrapping mod 37 to 01..37) on the
bare page 1 cipher runs alone, scoring with the repository's Spanish 4-gram model
(es-modern). Writes key.tsv reproducibly without using page 2's pencil notes.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from lang import lm

ALPHA27 = list("abcdefghijklmnñopqrstuvwxyz")


def load_runs(path: pathlib.Path, prefix: str = ""):
    runs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("@"):
            continue
        rid, toks, _ = line.split("\t", 2)
        if prefix and not rid.startswith(prefix):
            continue
        groups = [t for t in toks.split() if t != "|"]
        runs.append((rid, groups))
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
    p1_runs = load_runs(HERE / "transcription.txt", prefix="P1_")
    all_runs = load_runs(HERE / "transcription.txt")
    spec = lm.registry()[0]["es-modern"]
    scheme = spec["norm"]
    model = lm.load("es-modern", order=4, spaces=False)

    p1_tokens = {t for _, gs in p1_runs for t in gs}
    all_tokens = {t for _, gs in all_runs for t in gs}

    results = []
    for start in range(1, 38):
        table = {f"{(start - 1 + i) % 37 + 1:02d}": ch for i, ch in enumerate(ALPHA27)}
        cov = sum(t in table for t in p1_tokens) / len(p1_tokens)
        sc = score_table(model, scheme, table, p1_runs) if cov >= 0.8 else -99.0
        results.append((sc, cov, start, table))

    results.sort(key=lambda x: -x[0])
    sc_best, cov_best, start_best, best_table = results[0]
    sc_2nd, _, start_2nd, _ = results[1]
    print(f"Best 37-circle shift on bare page 1: A={start_best:02d} (cov={cov_best:.3f}, score={sc_best:.4f})")
    print(f"Runner-up:                           A={start_2nd:02d} (score={sc_2nd:.4f})")

    rows = ["# sign\tvalue\tbasis"]
    for i, ch in enumerate(ALPHA27):
        sign = f"{(start_best - 1 + i) % 37 + 1:02d}"
        status = "observed" if sign in all_tokens else "by rule (unseen)"
        rows.append(f"{sign}\t{ch}\t37-circle A={start_best:02d} ({status})")

    out = HERE / "key.tsv"
    out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"Wrote {out} ({len(rows) - 1} entries)")


if __name__ == "__main__":
    main()
