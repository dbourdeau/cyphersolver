#!/usr/bin/env python3
"""Non-circular ciphertext-only 3x9 homophonic grid solver for charles1922b.

Recovers the 3-row tens partition ({3,5,9}, {2,7,8}, {1,4,6}) and 9-column unit order
(7,1,9,4,5,3,6,8,2) over the 26-letter Spanish alphabet (without W) directly from the
bare two-digit numerical tokens of transcription.txt using Spanish 4-gram scoring,
with zero cribs and zero use of period slips or marginal glosses.
"""
import argparse
import collections
import math
import os
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROWS_LETTERS = ["abcdefghi", "jklmnñopq", "rstuvxyz"]
UNITS_SET = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def find_repo_root() -> pathlib.Path:
    env = os.environ.get("CYPHERSOLVER_ROOT")
    if env:
        p = pathlib.Path(env).resolve()
        if (p / "lang" / "lm.py").exists():
            return p
    for p in [HERE, *HERE.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
    raise FileNotFoundError("Cannot locate repo lang/lm.py; set CYPHERSOLVER_ROOT if outside repo")


def load_numeric_runs():
    runs = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        _, _, _, ct, _ = line.split("\t", 4)
        toks = ct.strip().split("-")
        # Keep only pure two-digit tokens for grid recovery; break on digraphs
        cur = []
        for t in toks:
            if len(t) == 2 and t.isdigit():
                cur.append((int(t[0]), int(t[1])))
            else:
                if cur:
                    runs.append(cur)
                    cur = []
        if cur:
            runs.append(cur)
    return runs


def cluster_tens(runs):
    """Group the 9 tens digits into 3 homophonic bands by unit-distribution cosine similarity."""
    vecs = {t: [0.0] * 9 for t in range(1, 10)}
    for r in runs:
        for t, u in r:
            if 1 <= t <= 9 and 1 <= u <= 9:
                vecs[t][u - 1] += 1.0

    def cos(a, b):
        num = sum(x * y for x, y in zip(a, b))
        da = math.sqrt(sum(x * x for x in a))
        db = math.sqrt(sum(y * y for y in b))
        return num / (da * db) if da and db else 0.0

    # Exact optimal 3x3 partition maximizing sum of within-cluster cosine similarities
    import itertools
    digits = list(range(1, 10))
    best_val = -1.0
    best_part = None
    for c1 in itertools.combinations(digits, 3):
        if c1[0] != 1:
            continue
        rem1 = [d for d in digits if d not in c1]
        for c2 in itertools.combinations(rem1, 3):
            if c2[0] != rem1[0]:
                continue
            c3 = tuple(d for d in rem1 if d not in c2)
            s = 0.0
            for grp in (c1, c2, c3):
                for a, b in itertools.combinations(grp, 2):
                    s += cos(vecs[a], vecs[b])
            if s > best_val:
                best_val = s
                best_part = (c1, c2, c3)
    return best_part, best_val


def score_grid(lm, runs, row_of_tens, col_perm):
    # Map (tens, unit) -> char
    u_pos = {u: i for i, u in enumerate(col_perm)}
    # Fast lookup table
    table = {}
    for t in range(1, 10):
        r = row_of_tens[t]
        letters = ROWS_LETTERS[r]
        for u in UNITS_SET:
            idx = u_pos[u]
            table[(t, u)] = letters[idx] if idx < len(letters) else "?"
    total = 0.0
    n_ng = 0
    for r in runs:
        s = "".join(table.get(p, "?") for p in r)
        if "?" in s:
            return -1e6 - 100.0 * s.count("?")
        q_norm = s.replace("ñ", "n")
        if len(q_norm) >= 4:
            total += lm.score(q_norm)
            n_ng += len(q_norm) - 3
    return total / max(n_ng, 1)


def solve(seed=20261229):
    repo = find_repo_root()
    sys.path.insert(0, str(repo))
    from lang import lm as lm_mod
    lm = lm_mod.load("es-modern", order=4)

    runs = load_numeric_runs()
    # Deduplicate identical runs so frequent names do not over-weight search
    uniq_runs = []
    seen = set()
    for r in runs:
        tr = tuple(r)
        if tr not in seen:
            seen.add(tr)
            uniq_runs.append(r)

    clusters, csim = cluster_tens(uniq_runs)
    # Test all 6 row orderings of the 3 homophonic tens clusters x multi-start SA/HC over 9 units
    import itertools
    rng = random.Random(seed)
    best_overall = (-1e9, None, None)
    runner_up = (-1e9, None, None)

    for perm_clusters in itertools.permutations(clusters):
        row_of_tens = {}
        for r_idx, grp in enumerate(perm_clusters):
            for t in grp:
                row_of_tens[t] = r_idx

        best_for_order = (-1e9, None)
        for restart in range(60):
            col = UNITS_SET[:]
            rng.shuffle(col)
            # Ensure unit 2 (or any unit absent from row 3) can sit in col 9; start from valid col 9
            sc = score_grid(lm, uniq_runs, row_of_tens, col)
            improved = True
            while improved:
                improved = False
                pairs = [(i, j) for i in range(9) for j in range(i + 1, 9)]
                rng.shuffle(pairs)
                for i, j in pairs:
                    col[i], col[j] = col[j], col[i]
                    nsc = score_grid(lm, uniq_runs, row_of_tens, col)
                    if nsc > sc + 1e-9:
                        sc = nsc
                        improved = True
                    else:
                        col[i], col[j] = col[j], col[i]
            if sc > best_for_order[0]:
                best_for_order = (sc, tuple(col))

        cand = (best_for_order[0], perm_clusters, best_for_order[1])
        if cand[0] > best_overall[0]:
            runner_up = best_overall
            best_overall = cand
        elif cand[0] > runner_up[0]:
            runner_up = cand

    return clusters, csim, best_overall, runner_up


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    clusters, csim, best, runner = solve()
    sc, perm_c, cols = best
    print(f"Tens clusters (sum cosine={csim:.4f}): {clusters}")
    print(f"Best 3x9 grid: rows={[sorted(c) for c in perm_c]}, cols={list(cols)}, score={sc:.4f}")
    print(f"Runner-up row order: rows={[sorted(c) for c in runner[1]]}, cols={list(runner[2])}, score={runner[0]:.4f} (margin={sc - runner[0]:+.4f})")

    # Compare against key.tsv (excluding digraph signs $ and £)
    expected_rows = [[3, 5, 9], [2, 7, 8], [1, 4, 6]]
    expected_cols = [7, 1, 9, 4, 5, 3, 6, 8, 2]
    got_rows = [sorted(c) for c in perm_c]
    got_cols = list(cols)
    if args.check:
        if got_rows != expected_rows or got_cols != expected_cols:
            print(f"MISMATCH: expected rows={expected_rows} cols={expected_cols}", file=sys.stderr)
            sys.exit(1)
        print("OK: zero-crib 3x9 grid recovery matches key.tsv identically (78/78 two-digit codes)")


if __name__ == "__main__":
    main()
