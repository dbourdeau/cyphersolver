#!/usr/bin/env python3
"""Self-contained Stage 22 200-trial shuffled-#4980 refit holdout control for piasecki1771.

Runs Regime A (Full-Page Cell Shuffle) and Regime B (Within-Row Cell Shuffle) refit
controls on #4980 for both Suite 1 (P=3 no-adjacent) and Suite 2 (C4 100-orbit) with
zero Row-9 hints, scoring every fitted grid blindly on real unshuffled #4938.

Usage (from repository root):
  python targets/piasecki1771/verification/stage22_shuffled_4980_refit_control.py --quick
  python targets/piasecki1771/verification/stage22_shuffled_4980_refit_control.py
"""
from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
sys.path.insert(0, str(HERE))

from stage22_polish_dp import (
    SyntaxScorer,
    build_v18_clean_lex,
    dp_superlinear,
    read_text_lf,
    resolve_repo_root,
)

CHRON_P4 = (3, 0, 2, 1)
CHRON_P3 = (0, 1, 2)
R09_4938_OCCUPIED = (0, 2, 7, 9, 11)


def parse_transcription(path: Path) -> dict[str, list[list[str]]]:
    pages: dict[str, list[list[str]]] = {}
    for ln in read_text_lf(path).splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("{"):
            continue
        parts = ln.split("\t")
        if len(parts) < 21:
            continue
        doc_id, pname, _ = parts[0].split("_")
        pages.setdefault(f"{doc_id}_{pname}", []).append(
            ["" if c.strip() == "_" else c.strip() for c in parts[1:21]]
        )
    return pages


def build_c4_orbits() -> list[list[tuple[int, int]]]:
    orbits = []
    for r in range(10):
        for c in range(10):
            orbits.append([(r, c), (c, 19 - r), (19 - r, 19 - c), (19 - c, r)])
    return orbits


def shuffle_pages_regime_a(norm_4980, rng):
    out = []
    for page in norm_4980:
        n_rows = len(page)
        coords, vals = [], []
        for r in range(n_rows):
            for c in range(20):
                if page[r][c]:
                    coords.append((r, c))
                    vals.append(page[r][c])
        rng.shuffle(vals)
        new_p = [["" for _ in range(20)] for _ in range(n_rows)]
        for (r, c), v in zip(coords, vals):
            new_p[r][c] = v
        out.append(new_p)
    return out


def shuffle_pages_regime_b(norm_4980, rng):
    out = []
    for page in norm_4980:
        new_p = []
        for row in page:
            r_copy = list(row)
            rng.shuffle(r_copy)
            new_p.append(r_copy)
        out.append(new_p)
    return out


def eval_o5_grid(grid, norm_pages, m5, chron) -> float:
    lp = 0.0
    nch = 0
    for page in norm_pages:
        n_rows = len(page)
        parts = []
        for pid in chron:
            for r in range(n_rows):
                grow = grid[r]
                prow = page[r]
                for c in range(20):
                    if grow[c] == pid and prow[c]:
                        parts.append(prow[c])
        s = "".join(parts)
        if s:
            lp += m5.score(s)
            nch += len(s)
    return lp / max(1, nch)


def eval_4938_metrics(grid, raw_4938, norm_4938, m5, syn, lex, lm_mod, chron):
    o5 = eval_o5_grid(grid, norm_4938, m5, chron)
    m5s_tot = 0.0
    m5s_ch = 0
    for page in raw_4938:
        n_rows = len(page)
        toks = []
        for pid in chron:
            for r in range(n_rows):
                grow = grid[r]
                prow = page[r]
                for c in range(20):
                    if grow[c] == pid and prow[c]:
                        toks.append(prow[c])
        _, _, joined = dp_superlinear(toks, lex)
        norm_sp = lm_mod.norm(joined, "modern", spaces=True)
        if norm_sp:
            m5s_tot += syn.m5_spaced.score(norm_sp)
            m5s_ch += len(norm_sp)
    m5_spaced = m5s_tot / max(1, m5s_ch)
    cnts: dict[int, int] = {}
    for c in R09_4938_OCCUPIED:
        p = grid[8][c]
        cnts[p] = cnts.get(p, 0) + 1
    r09_max = max(cnts.values())
    return o5, m5_spaced, r09_max


def make_random_p3_noadj(rng):
    grid = []
    for _ in range(20):
        row = [rng.randrange(3)]
        for _ in range(19):
            prev = row[-1]
            row.append((prev + 1 + rng.randrange(2)) % 3)
        grid.append(row)
    return grid


def fit_p3_noadj(norm_4980, m5, rng, steps: int):
    grid = make_random_p3_noadj(rng)
    n_pages = len(norm_4980)
    cache = [[(0.0, 0) for _ in range(3)] for _ in range(n_pages)]

    def stream_o5(k, pid):
        page = norm_4980[k]
        parts = []
        for r in range(len(page)):
            grow = grid[r]
            prow = page[r]
            for c in range(20):
                if grow[c] == pid and prow[c]:
                    parts.append(prow[c])
        s = "".join(parts)
        return (m5.score(s), len(s)) if s else (0.0, 0)

    tot_lp = 0.0
    tot_nch = 0
    for k in range(n_pages):
        for p in range(3):
            lp, nch = stream_o5(k, p)
            cache[k][p] = (lp, nch)
            tot_lp += lp
            tot_nch += nch

    cur_score = tot_lp / max(1, tot_nch)
    best_score = cur_score
    best_grid = [row[:] for row in grid]

    for step in range(steps):
        t = 0.025 * ((0.001 / 0.025) ** (step / max(1, steps - 1)))
        r = rng.randrange(20)
        c = rng.randrange(20)
        old_p = grid[r][c]
        cands = [
            p for p in range(3)
            if p != old_p
            and (c == 0 or grid[r][c - 1] != p)
            and (c == 19 or grid[r][c + 1] != p)
        ]
        if not cands:
            continue
        new_p = cands[0] if len(cands) == 1 else rng.choice(cands)
        grid[r][c] = new_p

        dlp = 0.0
        dnch = 0
        updates = []
        for k in range(n_pages):
            if r >= len(norm_4980[k]):
                continue
            for p in (old_p, new_p):
                olp, onch = cache[k][p]
                nlp, nnch = stream_o5(k, p)
                dlp += (nlp - olp)
                dnch += (nnch - onch)
                updates.append((k, p, nlp, nnch))

        new_score = (tot_lp + dlp) / max(1, tot_nch + dnch)
        diff = new_score - cur_score
        if diff >= 0.0 or rng.random() < math.exp(diff / t):
            cur_score = new_score
            tot_lp += dlp
            tot_nch += dnch
            for k, p, nlp, nnch in updates:
                cache[k][p] = (nlp, nnch)
            if cur_score > best_score:
                best_score = cur_score
                best_grid = [row[:] for row in grid]
        else:
            grid[r][c] = old_p

    return best_grid


def fit_c4_orbit(norm_4980, m5, orbits, rng, steps: int):
    state = [rng.randrange(4) for _ in range(100)]
    grid = [[0] * 20 for _ in range(20)]
    for oi, orb in enumerate(orbits):
        s = state[oi]
        for k, (r, c) in enumerate(orb):
            grid[r][c] = CHRON_P4[(k - s) % 4]

    n_pages = len(norm_4980)
    cache = [[(0.0, 0) for _ in range(4)] for _ in range(n_pages)]

    def stream_o5(k, pid):
        page = norm_4980[k]
        parts = []
        for r in range(len(page)):
            grow = grid[r]
            prow = page[r]
            for c in range(20):
                if grow[c] == pid and prow[c]:
                    parts.append(prow[c])
        s = "".join(parts)
        return (m5.score(s), len(s)) if s else (0.0, 0)

    def adj_count():
        return sum(1 for r in range(20) for c in range(19) if grid[r][c] == grid[r][c + 1])

    tot_lp = 0.0
    tot_nch = 0
    for k in range(n_pages):
        for p in range(4):
            lp, nch = stream_o5(k, p)
            cache[k][p] = (lp, nch)
            tot_lp += lp
            tot_nch += nch
    cur_adj = adj_count()
    cur_obj = (tot_lp / max(1, tot_nch)) - 0.002 * cur_adj
    best_obj = cur_obj
    best_grid = [row[:] for row in grid]

    for step in range(steps):
        t = 0.025 * ((0.001 / 0.025) ** (step / max(1, steps - 1)))
        oi = rng.randrange(100)
        old_s = state[oi]
        new_s = (old_s + 1 + rng.randrange(3)) % 4
        orb = orbits[oi]
        state[oi] = new_s
        for k, (r, c) in enumerate(orb):
            grid[r][c] = CHRON_P4[(k - new_s) % 4]

        dlp = 0.0
        dnch = 0
        updates = []
        for k in range(n_pages):
            for p in range(4):
                olp, onch = cache[k][p]
                nlp, nnch = stream_o5(k, p)
                dlp += (nlp - olp)
                dnch += (nnch - onch)
                updates.append((k, p, nlp, nnch))
        new_adj = adj_count()
        new_obj = ((tot_lp + dlp) / max(1, tot_nch + dnch)) - 0.002 * new_adj
        diff = new_obj - cur_obj
        if diff >= 0.0 or rng.random() < math.exp(diff / t):
            cur_obj = new_obj
            tot_lp += dlp
            tot_nch += dnch
            cur_adj = new_adj
            for k, p, nlp, nnch in updates:
                cache[k][p] = (nlp, nnch)
            if cur_obj > best_obj:
                best_obj = cur_obj
                best_grid = [row[:] for row in grid]
        else:
            state[oi] = old_s
            for k, (r, c) in enumerate(orb):
                grid[r][c] = CHRON_P4[(k - old_s) % 4]

    return best_grid


def summarize_dist(real_val, vals):
    n = len(vals)
    mean = sum(vals) / n
    var = sum((x - mean) ** 2 for x in vals) / max(1, n - 1)
    sd = math.sqrt(var)
    vmax = max(vals)
    z = (real_val - mean) / sd if sd > 1e-12 else 0.0
    ge = sum(1 for x in vals if x >= real_val)
    p_emp = (ge + 1) / (n + 1)
    return {
        "real": round(real_val, 4),
        "ctrl_mean": round(mean, 4),
        "ctrl_sd": round(sd, 4),
        "ctrl_max": round(vmax, 4),
        "z_score": round(z, 2),
        "ge_count": ge,
        "n_trials": n,
        "p_empirical": round(p_emp, 5),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Fair 200-trial shuffled-#4980 refit holdout control.")
    ap.add_argument("--quick", action="store_true", help="Fast smoke test (3 trials/regime x 100 steps)")
    ap.add_argument("--trials", type=int, default=100, help="Trials per regime (default: 100)")
    ap.add_argument("--steps", type=int, default=2000, help="SA steps per fit (default: 2000)")
    ap.add_argument("--repo-root", type=str, default=None, help="Path to cyphersolver repo root")
    ap.add_argument("--out", type=str, default=None, help="Optional output JSON path (writes nothing if omitted)")
    args = ap.parse_args()

    n_trials = 3 if args.quick else args.trials
    sa_steps = 100 if args.quick else args.steps

    t0 = time.time()
    repo_root = resolve_repo_root(args.repo_root)
    sys.path.insert(0, str(repo_root))
    from lang import lm

    pages = parse_transcription(TARGET_DIR / "transcription_v16.txt")
    m5 = lm.load("pl-1790", order=5, spaces=False)
    syn = SyntaxScorer(repo_root, lm)
    lex = build_v18_clean_lex(repo_root)
    orbits = build_c4_orbits()

    raw_4980 = [pages[k] for k in ("4980_p1", "4980_p2", "4980_p3", "4980_p4")]
    raw_4938 = [pages[k] for k in ("4938_p1", "4938_p2")]
    norm_4980 = [[[lm.norm(c, "modern", spaces=False) for c in row] for row in p] for p in raw_4980]
    norm_4938 = [[[lm.norm(c, "modern", spaces=False) for c in row] for row in p] for p in raw_4938]

    rng = random.Random(20260417)
    results = {"n_trials_per_regime": n_trials, "sa_steps": sa_steps, "suites": {}}

    for suite_name, fitter, chron in [
        ("Suite1_P3_NoAdj", lambda n4, r: fit_p3_noadj(n4, m5, r, sa_steps), CHRON_P3),
        ("Suite2_C4_100Orbit", lambda n4, r: fit_c4_orbit(n4, m5, orbits, r, sa_steps), CHRON_P4),
    ]:
        print(f"\n=== {suite_name} (trials={n_trials}/regime, steps={sa_steps}) ===", flush=True)
        g_real = fitter(norm_4980, random.Random(1001))
        r_o5, r_m5s, r_r09 = eval_4938_metrics(g_real, raw_4938, norm_4938, m5, syn, lex, lm, chron)
        print(f"  Real #4980 -> #4938: o5={r_o5:.4f}  m5_spaced={r_m5s:.4f}  R09_max={r_r09}/5", flush=True)
        suite_res = {
            "real_4938": {"o5": round(r_o5, 4), "m5_spaced": round(r_m5s, 4), "r09_max": r_r09},
            "regimes": {},
        }
        for reg_name, shuffler in [
            ("RegimeA_FullPageCellShuffle", shuffle_pages_regime_a),
            ("RegimeB_WithinRowCellShuffle", shuffle_pages_regime_b),
        ]:
            t_reg = time.time()
            o5_vals, m5s_vals, r09_vals = [], [], []
            for trial in range(n_trials):
                shuf = shuffler(norm_4980, rng)
                g_shuf = fitter(shuf, random.Random(2000 + trial))
                s_o5, s_m5s, s_r09 = eval_4938_metrics(g_shuf, raw_4938, norm_4938, m5, syn, lex, lm, chron)
                o5_vals.append(s_o5)
                m5s_vals.append(s_m5s)
                r09_vals.append(s_r09)
            st_o5 = summarize_dist(r_o5, o5_vals)
            st_m5s = summarize_dist(r_m5s, m5s_vals)
            st_r09 = summarize_dist(float(r_r09), [float(x) for x in r09_vals])
            suite_res["regimes"][reg_name] = {
                "o5": st_o5,
                "m5_spaced": st_m5s,
                "r09_max": st_r09,
                "elapsed_s": round(time.time() - t_reg, 1),
            }
            print(
                f"  {reg_name} ({time.time() - t_reg:.1f}s): "
                f"o5 z={st_o5['z_score']:+.2f} p={st_o5['p_empirical']:.5f} (ge={st_o5['ge_count']}/{n_trials}) | "
                f"m5s z={st_m5s['z_score']:+.2f} p={st_m5s['p_empirical']:.5f} | "
                f"R09_max real={r_r09}/5 ctrl_mean={st_r09['ctrl_mean']:.2f}",
                flush=True,
            )
        results["suites"][suite_name] = suite_res

    if args.out:
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"Wrote {out_p}", flush=True)

    print(f"\n[DONE] Elapsed: {time.time() - t0:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
