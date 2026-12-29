#!/usr/bin/env python3
"""Non-circular ciphertext-only 3x10 coordinate-grid solver for dussart1914 (XXI.9.962.2-2).

Exhaustively searches all valid 3x10 coordinate assignments over the five recurring tens digits
{1, 2, 3, 4, 7} and both column orderings (1..9,0 vs 0..9), scored with es-modern 4-grams.
Leaves unattested tens-digit 6 (singleton 64 in 17.78.21.72.64) honestly open.
"""
import argparse
import collections
import itertools
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ALPHA = "abcdefghijklmnopqrstuvwxyz"


def find_repo_root():
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
        return alt
    raise FileNotFoundError("Cannot locate repo lang/lm.py")


def load_runs(path: pathlib.Path):
    runs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("@"):
            continue
        pg, rid, toks, ctx = line.split("\t", 3)
        runs.append((pg.strip(), rid.strip(), [int(x) for x in toks.strip().split(".")], ctx.strip()))
    return runs


def solve(runs):
    root = find_repo_root()
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))
    from lang import lm
    es = lm.load("es-modern")

    # Deduplicate identical runs so repeated names do not inflate scoring
    unique_runs = []
    seen = set()
    for _, rid, ns, _ in runs:
        t = tuple(ns)
        if t not in seen:
            seen.add(t)
            unique_runs.append((rid, ns))

    # Recurring tens digits (tens appearing with >=2 distinct units digits)
    by_tens = collections.defaultdict(set)
    for _, _, ns, _ in runs:
        for x in ns:
            by_tens[x // 10].add(x % 10)
    tens_list = sorted(t for t, us in by_tens.items() if len(us) >= 2)
    open_tens = sorted(t for t, us in by_tens.items() if len(us) < 2)

    results = []
    for col_mode in ["1..9,0", "0..9"]:
        for rows in itertools.product([0, 1, 2], repeat=len(tens_list)):
            if len(set(rows)) < 3:
                continue
            tmap = dict(zip(tens_list, rows))
            ok = True
            tot = 0.0
            n_ng = 0
            for _, ns in unique_runs:
                chars = []
                for x in ns:
                    t, u = x // 10, x % 10
                    if t not in tmap:
                        continue
                    r = tmap[t]
                    c = (u - 1) % 10 if col_mode == "1..9,0" else u
                    idx = r * 10 + c
                    if idx >= 26:
                        ok = False
                        break
                    chars.append(ALPHA[idx])
                if not ok:
                    break
                s = "".join(chars)
                if len(s) >= 4:
                    tot += es.score(s) * (len(s) - 3)
                    n_ng += (len(s) - 3)
            if ok and n_ng > 0:
                results.append((tot / n_ng, col_mode, tmap))
    results.sort(reverse=True)
    return results, open_tens


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    runs = load_runs(HERE / "transcription.txt")
    counts = collections.Counter(x for _, _, ns, _ in runs for x in ns)
    results, open_tens = solve(runs)
    best_sc, best_cm, best_tm = results[0]
    runner_sc = results[1][0]
    print(f"Tested {len(results)} valid 3x10 coordinate grids (open tens={open_tens})")
    print(f"Winner: cols={best_cm}, tens->row={best_tm}, score={best_sc:.4f} (runner-up {runner_sc:.4f}, margin +{best_sc - runner_sc:.4f})")

    lines = [
        "# 3x10 homophonic coordinate grid for dussart1914 (CEHM-Carso XXI.9.962.2-2)",
        "# Recovered ciphertext-only by derive_key.py (exhaustive 3x10 search, zero cribs).",
        "# 3x10 homophonic coordinate grid recovered by exhaustive Spanish 4-gram search
        "# Unattested tens digits remain open
        "code\tletter\tcount\trow\tcol",
    ]
    recovered = {}
    for code in sorted(counts):
        t, u = code // 10, code % 10
        if t in best_tm:
            r = best_tm[t]
            c = (u - 1) % 10 if best_cm == "1..9,0" else u
            ch = ALPHA[r * 10 + c]
            recovered[f"{code:02d}"] = ch
            lines.append(f"{code:02d}\t{ch}\t{counts[code]}\t{r}\t{u}")
        else:
            lines.append(f"{code:02d}\t\t{counts[code]}\topen\t{u}")
    out_txt = "\n".join(lines) + "\n"

    if args.write:
        (HERE / "key.tsv").write_text(out_txt, encoding="utf-8")
        print(f"Wrote {HERE / 'key.tsv'}")
    if args.check:
        existing = {}
        for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#") or line.startswith("code\t"):
                continue
            p = line.split("\t")
            if p[1].strip():
                existing[p[0].strip()] = p[1].strip()
        assert existing == recovered, f"Mismatch between key.tsv and derive_key.py!"
        print(f"OK: zero-crib derive_key.py reproduces all {len(recovered)} mapped entries of key.tsv identically.")


if __name__ == "__main__":
    main()
