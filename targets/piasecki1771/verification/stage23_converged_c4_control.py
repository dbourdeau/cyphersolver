#!/usr/bin/env python3
"""Stage 23: Converged 200-trial unpinned (pin_r09=False) #4980-only 100-orbit C4
shuffled-refit holdout control for piasecki1771.

Uses a Numba-JIT parallel integer 5-gram SA kernel (with pure-Python/NumPy fallback)
to run the exact same unpinned multi-restart converged 100-orbit C4 fitter (evaluating
both C4_CW and C4_CCW and picking strictly by #4980 training objective, 0 lookahead at
#4938) on real #4980 and on 100 Regime A (Full-Page Cell Shuffle) + 100 Regime B
(Within-Row Cell Shuffle) controls, scoring every fitted grille blindly on real #4938.

Usage (from repository root):
  python targets/piasecki1771/verification/stage23_converged_c4_control.py --quick
  python targets/piasecki1771/verification/stage23_converged_c4_control.py
"""
from __future__ import annotations

import argparse
import json
import math
import random
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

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

try:
    from numba import njit, prange
    HAS_NUMBA = True
except Exception:
    HAS_NUMBA = False

CHRON_P4 = (3, 0, 2, 1)
R09_4938_OCCUPIED = (0, 2, 7, 9, 11)
BOS = "niez"


def ensure_pl1790_corpus(repo_root: Path) -> None:
    corp = repo_root / "lang" / "corpora" / "pl-1790.txt"
    if corp.is_file():
        return
    builder = repo_root / "lang" / "build_pl1790.py"
    if builder.is_file():
        print("[BOOTSTRAP] lang/corpora/pl-1790.txt missing; running lang/build_pl1790.py ...", flush=True)
        subprocess.run([sys.executable, str(builder)], cwd=str(repo_root), check=True)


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


def make_orbit_arrays(kind: str) -> tuple[np.ndarray, np.ndarray]:
    """Return (orb_r[100,4], orb_c[100,4]) int32 arrays."""
    or_r = np.zeros((100, 4), dtype=np.int32)
    or_c = np.zeros((100, 4), dtype=np.int32)
    idx = 0
    for r in range(10):
        for c in range(10):
            if kind == "C4_CW":
                pts = ((r, c), (c, 19 - r), (19 - r, 19 - c), (19 - c, r))
            else:
                pts = ((r, c), (19 - c, r), (19 - r, 19 - c), (c, 19 - r))
            for j in range(4):
                or_r[idx, j] = pts[j][0]
                or_c[idx, j] = pts[j][1]
            idx += 1
    return or_r, or_c


def encode_pages_flat(norm_pages: list[list[list[str]]], alpha_idx: dict[str, int]):
    """Pack 4 pages into flat int32 char arrays: offsets[4,20,20], lengths[4,20,20], chars[total]."""
    offsets = np.zeros((4, 20, 20), dtype=np.int32)
    lengths = np.zeros((4, 20, 20), dtype=np.int32)
    nrows = np.zeros(4, dtype=np.int32)
    buf: list[int] = []
    for k, page in enumerate(norm_pages):
        nrows[k] = len(page)
        for r in range(len(page)):
            for c in range(20):
                s = page[r][c]
                offsets[k, r, c] = len(buf)
                cnt = 0
                for ch in s:
                    if ch in alpha_idx:
                        buf.append(alpha_idx[ch])
                        cnt += 1
                lengths[k, r, c] = cnt
    chars = np.array(buf, dtype=np.int32)
    return offsets, lengths, nrows, chars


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


if HAS_NUMBA:
    @njit(cache=False)
    def _eval_o5_numba(grid, offsets, lengths, nrows, chars, lp_table, bos_ids):
        A = 26
        A4 = 26 * 26 * 26 * 26
        tot_lp = 0.0
        tot_n = 0
        for k in range(4):
            R = nrows[k]
            for pid in range(4):
                ctx = bos_ids[0] * 17576 + bos_ids[1] * 676 + bos_ids[2] * 26 + bos_ids[3]
                for r in range(R):
                    for c in range(20):
                        if grid[r, c] == pid:
                            ln = lengths[k, r, c]
                            if ln > 0:
                                off = offsets[k, r, c]
                                for j in range(ln):
                                    ch = chars[off + j]
                                    idx = ctx * A + ch
                                    tot_lp += lp_table[idx]
                                    ctx = idx % A4
                                    tot_n += 1
        return tot_lp / max(1, tot_n)

    @njit(cache=False)
    def _adj_numba(grid):
        a = 0
        for r in range(20):
            for c in range(19):
                if grid[r, c] == grid[r, c + 1]:
                    a += 1
        return a

    @njit(cache=False)
    def _fit_one_kind_numba(
        orb_r, orb_c, offsets, lengths, nrows, chars, lp_table, bos_ids, restarts, steps, seed
    ):
        chron = np.array([3, 0, 2, 1], dtype=np.int32)
        np.random.seed(seed)
        best_obj = -1e18
        best_o5 = -1e18
        best_adj = 999
        best_grid = np.zeros((20, 20), dtype=np.int32)

        for _ in range(restarts):
            states = np.random.randint(0, 4, size=100)
            grid = np.zeros((20, 20), dtype=np.int32)
            for oi in range(100):
                st = states[oi]
                for j in range(4):
                    grid[orb_r[oi, j], orb_c[oi, j]] = chron[(j - st) & 3]

            cur_o5 = _eval_o5_numba(grid, offsets, lengths, nrows, chars, lp_table, bos_ids)
            cur_adj = _adj_numba(grid)
            t_start = 0.04
            t_end = 0.0005
            ratio = (t_end / t_start) ** (1.0 / max(1, steps - 1))
            T = t_start
            lam = 0.004

            for step in range(steps):
                cur_obj = cur_o5 - lam * cur_adj
                if np.random.random() < 0.80:
                    oi = np.random.randint(0, 100)
                    old_s = states[oi]
                    new_s = (old_s + 1 + np.random.randint(0, 3)) & 3
                    states[oi] = new_s
                    for j in range(4):
                        grid[orb_r[oi, j], orb_c[oi, j]] = chron[(j - new_s) & 3]
                    no5 = _eval_o5_numba(grid, offsets, lengths, nrows, chars, lp_table, bos_ids)
                    nadj = _adj_numba(grid)
                    nobj = no5 - lam * nadj
                    diff = nobj - cur_obj
                    if diff >= 0.0 or np.random.random() < math.exp(diff / T):
                        cur_o5 = no5
                        cur_adj = nadj
                        final_obj = no5 - lam * nadj
                        if final_obj > best_obj:
                            best_obj = final_obj
                            best_o5 = no5
                            best_adj = nadj
                            best_grid = grid.copy()
                    else:
                        states[oi] = old_s
                        for j in range(4):
                            grid[orb_r[oi, j], orb_c[oi, j]] = chron[(j - old_s) & 3]
                else:
                    o1 = np.random.randint(0, 100)
                    o2 = np.random.randint(0, 99)
                    if o2 >= o1:
                        o2 += 1
                    s1 = states[o1]
                    s2 = states[o2]
                    if s1 != s2:
                        states[o1] = s2
                        states[o2] = s1
                        for j in range(4):
                            grid[orb_r[o1, j], orb_c[o1, j]] = chron[(j - s2) & 3]
                            grid[orb_r[o2, j], orb_c[o2, j]] = chron[(j - s1) & 3]
                        no5 = _eval_o5_numba(grid, offsets, lengths, nrows, chars, lp_table, bos_ids)
                        nadj = _adj_numba(grid)
                        nobj = no5 - lam * nadj
                        diff = nobj - cur_obj
                        if diff >= 0.0 or np.random.random() < math.exp(diff / T):
                            cur_o5 = no5
                            cur_adj = nadj
                            final_obj = no5 - lam * nadj
                            if final_obj > best_obj:
                                best_obj = final_obj
                                best_o5 = no5
                                best_adj = nadj
                                best_grid = grid.copy()
                        else:
                            states[o1] = s1
                            states[o2] = s2
                            for j in range(4):
                                grid[orb_r[o1, j], orb_c[o1, j]] = chron[(j - s1) & 3]
                                grid[orb_r[o2, j], orb_c[o2, j]] = chron[(j - s2) & 3]
                T *= ratio

        return best_grid, best_o5, best_adj, best_obj

    @njit(parallel=True, cache=False)
    def _fit_batch_numba(
        all_offsets, all_lengths, all_nrows, all_chars, all_char_starts,
        cw_r, cw_c, ccw_r, ccw_c, lp_table, bos_ids, restarts, steps, seed_base
    ):
        n_trials = all_offsets.shape[0]
        out_grids = np.zeros((n_trials, 20, 20), dtype=np.int32)
        out_o5 = np.zeros(n_trials, dtype=np.float64)
        out_adj = np.zeros(n_trials, dtype=np.int32)
        for ti in prange(n_trials):
            c0 = all_char_starts[ti]
            c1 = all_char_starts[ti + 1]
            ch = all_chars[c0:c1]
            g_cw, o5_cw, adj_cw, obj_cw = _fit_one_kind_numba(
                cw_r, cw_c, all_offsets[ti], all_lengths[ti], all_nrows[ti],
                ch, lp_table, bos_ids, restarts, steps, seed_base + ti * 2
            )
            g_ccw, o5_ccw, adj_ccw, obj_ccw = _fit_one_kind_numba(
                ccw_r, ccw_c, all_offsets[ti], all_lengths[ti], all_nrows[ti],
                ch, lp_table, bos_ids, restarts, steps, seed_base + ti * 2 + 1
            )
            if obj_cw >= obj_ccw:
                out_grids[ti] = g_cw
                out_o5[ti] = o5_cw
                out_adj[ti] = adj_cw
            else:
                out_grids[ti] = g_ccw
                out_o5[ti] = o5_ccw
                out_adj[ti] = adj_ccw
        return out_grids, out_o5, out_adj


def fit_single_fallback(norm_4980, m5, restarts, steps, seed):
    """Portable pure-Python fallback if Numba is not installed."""
    rng = random.Random(seed)
    best_all = (-1e18, None, -1e18, 999)
    for kind in ("C4_CW", "C4_CCW"):
        or_r, or_c = make_orbit_arrays(kind)
        for _ in range(restarts):
            states = [rng.randrange(4) for _ in range(100)]
            grid = [[0] * 20 for _ in range(20)]
            for oi in range(100):
                for j in range(4):
                    grid[or_r[oi, j]][or_c[oi, j]] = CHRON_P4[(j - states[oi]) & 3]

            def eval_o5():
                lp, nch = 0.0, 0
                for page in norm_4980:
                    for pid in range(4):
                        s = BOS + "".join(
                            page[r][c] for r in range(len(page)) for c in range(20)
                            if grid[r][c] == pid and page[r][c]
                        )
                        idx = m5.encode(s)
                        if len(idx) > 4:
                            lp += float(m5.score_idx(idx))
                            nch += len(idx) - 4
                return lp / max(1, nch)

            def adj():
                return sum(1 for r in range(20) for c in range(19) if grid[r][c] == grid[r][c + 1])

            cur_o5, cur_adj = eval_o5(), adj()
            t_start, t_end = 0.04, 0.0004
            ratio = (t_end / t_start) ** (1.0 / max(1, steps - 1))
            T = t_start
            for step in range(steps):
                lam = 0.003 + 0.017 * (step / max(1, steps - 1))
                cur_obj = cur_o5 - lam * cur_adj
                oi = rng.randrange(100)
                old_s = states[oi]
                new_s = (old_s + rng.randint(1, 3)) & 3
                states[oi] = new_s
                for j in range(4):
                    grid[or_r[oi, j]][or_c[oi, j]] = CHRON_P4[(j - new_s) & 3]
                no5, nadj = eval_o5(), adj()
                nobj = no5 - lam * nadj
                if nobj >= cur_obj or rng.random() < math.exp((nobj - cur_obj) / T):
                    cur_o5, cur_adj = no5, nadj
                    fobj = no5 - 0.020 * nadj
                    if fobj > best_all[0]:
                        best_all = (fobj, [row[:] for row in grid], no5, nadj)
                else:
                    states[oi] = old_s
                    for j in range(4):
                        grid[or_r[oi, j]][or_c[oi, j]] = CHRON_P4[(j - old_s) & 3]
                T *= ratio
    return np.array(best_all[1], dtype=np.int32), best_all[2], best_all[3]


def eval_4938_metrics(grid, raw_4938, norm_4938, m5, syn, lex, lm_mod):
    # o5 on #4938
    lp, nch = 0.0, 0
    for page in norm_4938:
        for pid in range(4):
            s = BOS + "".join(
                page[r][c] for r in range(len(page)) for c in range(20)
                if grid[r][c] == pid and page[r][c]
            )
            idx = m5.encode(s)
            if len(idx) > 4:
                lp += float(m5.score_idx(idx))
                nch += len(idx) - 4
    o5 = lp / max(1, nch)

    # m5_spaced via DP segmentation
    m5s_tot, m5s_ch = 0.0, 0
    for page in raw_4938:
        toks = [
            page[r][c]
            for pid in CHRON_P4
            for r in range(len(page))
            for c in range(20)
            if grid[r][c] == pid and page[r][c]
        ]
        _, _, joined = dp_superlinear(toks, lex)
        norm_sp = lm_mod.norm(joined, "modern", spaces=True)
        if norm_sp:
            m5s_tot += float(syn.m5_spaced.score(norm_sp))
            m5s_ch += len(norm_sp)
    m5_spaced = m5s_tot / max(1, m5s_ch)

    cnts: dict[int, int] = {}
    for c in R09_4938_OCCUPIED:
        p = int(grid[8][c])
        cnts[p] = cnts.get(p, 0) + 1
    r09_max = max(cnts.values())
    return o5, m5_spaced, r09_max


def summarize_dist(real_val: float, vals: list[float]) -> dict:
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
    ap = argparse.ArgumentParser(description="Converged 200-trial unpinned #4980-only C4 shuffled-refit control.")
    ap.add_argument("--quick", action="store_true", help="Fast smoke test (3 trials/regime, 2 restarts x 1000 steps)")
    ap.add_argument("--full", action="store_true", help="Full 200-trial converged run (default)")
    ap.add_argument("--trials", type=int, default=100, help="Trials per regime (default: 100)")
    ap.add_argument("--restarts", type=int, default=15, help="SA restarts per C4 direction (default: 15)")
    ap.add_argument("--steps", type=int, default=20000, help="SA steps per restart (default: 20000)")
    ap.add_argument("--repo-root", type=str, default=None, help="Path to cyphersolver repo root")
    ap.add_argument("--out", type=str, default=None, help="Optional output prefix (writes .json and .md; nothing if omitted)")
    args = ap.parse_args()

    n_trials = 3 if args.quick else args.trials
    restarts = 2 if args.quick else args.restarts
    steps = 1000 if args.quick else args.steps

    t0 = time.time()
    repo_root = resolve_repo_root(args.repo_root)
    ensure_pl1790_corpus(repo_root)
    sys.path.insert(0, str(repo_root))
    from lang import lm

    pages = parse_transcription(TARGET_DIR / "transcription_v16.txt")
    m5 = lm.load("pl-1790", order=5, spaces=False)
    syn = SyntaxScorer(repo_root, lm)
    lex = build_v18_clean_lex(repo_root)

    raw_4980 = [pages[k] for k in ("4980_p1", "4980_p2", "4980_p3", "4980_p4")]
    raw_4938 = [pages[k] for k in ("4938_p1", "4938_p2")]
    norm_4980 = [[[lm.norm(c, "modern", spaces=False) for c in row] for row in p] for p in raw_4980]
    norm_4938 = [[[lm.norm(c, "modern", spaces=False) for c in row] for row in p] for p in raw_4938]

    cw_r, cw_c = make_orbit_arrays("C4_CW")
    ccw_r, ccw_c = make_orbit_arrays("C4_CCW")
    bos_ids = np.array([m5.index[c] for c in BOS], dtype=np.int32)
    lp_table = m5.lp.astype(np.float32)

    engine = "Numba parallel JIT" if HAS_NUMBA else "pure-Python fallback"
    print(
        f"=== Stage 23 Converged Unpinned C4 Control ({engine}, pin_r09=False, "
        f"{restarts}x{steps}={restarts*steps:,} steps/dir, {n_trials} trials/regime) ===",
        flush=True,
    )

    def run_batch(datasets, seed_base):
        if HAS_NUMBA:
            n = len(datasets)
            all_off = np.zeros((n, 4, 20, 20), dtype=np.int32)
            all_len = np.zeros((n, 4, 20, 20), dtype=np.int32)
            all_nr = np.zeros((n, 4), dtype=np.int32)
            char_chunks = []
            starts = [0]
            for i, ds in enumerate(datasets):
                off, ln, nr, ch = encode_pages_flat(ds, m5.index)
                all_off[i] = off
                all_len[i] = ln
                all_nr[i] = nr
                char_chunks.append(ch)
                starts.append(starts[-1] + len(ch))
            all_ch = np.concatenate(char_chunks) if char_chunks else np.zeros(0, dtype=np.int32)
            all_st = np.array(starts, dtype=np.int32)
            return _fit_batch_numba(
                all_off, all_len, all_nr, all_ch, all_st,
                cw_r, cw_c, ccw_r, ccw_c, lp_table, bos_ids, restarts, steps, seed_base
            )
        grids, o5s, adjs = [], [], []
        for i, ds in enumerate(datasets):
            g, o5v, adv = fit_single_fallback(ds, m5, restarts, steps, seed_base + i)
            grids.append(g)
            o5s.append(o5v)
            adjs.append(adv)
        return np.array(grids, dtype=np.int32), np.array(o5s, dtype=np.float64), np.array(adjs, dtype=np.int32)

    # 1. Real #4980 unpinned fit
    t_real = time.time()
    real_grids, real_train_o5, real_adj = run_batch([norm_4980], 23000)
    g_real = real_grids[0]
    r_o5, r_m5s, r_r09 = eval_4938_metrics(g_real, raw_4938, norm_4938, m5, syn, lex, lm)
    print(
        f"  Real #4980 ({time.time()-t_real:.1f}s): train_o5={real_train_o5[0]:.4f} adj={real_adj[0]} | "
        f"BLIND #4938 o5={r_o5:.4f} m5_spaced={r_m5s:.4f} R09_max={r_r09}/5",
        flush=True,
    )

    rng = random.Random(20261213)
    results = {
        "engine": engine,
        "pin_r09": False,
        "restarts_per_dir": restarts,
        "steps_per_restart": steps,
        "n_trials_per_regime": n_trials,
        "real_4980_train_o5": round(float(real_train_o5[0]), 4),
        "real_4980_adj": int(real_adj[0]),
        "real_4938": {"o5": round(r_o5, 4), "m5_spaced": round(r_m5s, 4), "r09_max": int(r_r09)},
        "regimes": {},
    }

    for reg_idx, (reg_name, shuffler) in enumerate([
        ("RegimeA_FullPageCellShuffle", shuffle_pages_regime_a),
        ("RegimeB_WithinRowCellShuffle", shuffle_pages_regime_b),
    ]):
        t_reg = time.time()
        datasets = [shuffler(norm_4980, rng) for _ in range(n_trials)]
        grids, tr_o5s, adjs = run_batch(datasets, 24000 + reg_idx * 10000)
        o5_vals, m5s_vals, r09_vals = [], [], []
        for i in range(n_trials):
            s_o5, s_m5s, s_r09 = eval_4938_metrics(grids[i], raw_4938, norm_4938, m5, syn, lex, lm)
            o5_vals.append(s_o5)
            m5s_vals.append(s_m5s)
            r09_vals.append(s_r09)
        st_o5 = summarize_dist(r_o5, o5_vals)
        st_m5s = summarize_dist(r_m5s, m5s_vals)
        st_r09 = summarize_dist(float(r_r09), [float(x) for x in r09_vals])
        r09_exact5 = sum(1 for x in r09_vals if x == 5)
        results["regimes"][reg_name] = {
            "o5": st_o5,
            "m5_spaced": st_m5s,
            "r09_max": st_r09,
            "ctrl_r09_5of5_count": r09_exact5,
            "ctrl_mean_adj": round(float(np.mean(adjs)), 2),
            "elapsed_s": round(time.time() - t_reg, 1),
        }
        print(
            f"  {reg_name} ({time.time()-t_reg:.1f}s, mean_adj={np.mean(adjs):.2f}): "
            f"o5 z={st_o5['z_score']:+.2f} p={st_o5['p_empirical']:.5f} (ge={st_o5['ge_count']}/{n_trials}) | "
            f"m5s z={st_m5s['z_score']:+.2f} p={st_m5s['p_empirical']:.5f} (ge={st_m5s['ge_count']}/{n_trials}) | "
            f"R09_max real={r_r09}/5 ctrl_mean={st_r09['ctrl_mean']:.2f} (5/5 in {r09_exact5}/{n_trials})",
            flush=True,
        )

    if args.out:
        out_base = Path(args.out)
        out_base.parent.mkdir(parents=True, exist_ok=True)
        jpath = out_base.with_suffix(".json")
        mpath = out_base.with_suffix(".md")
        jpath.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8", newline="\n")
        lines = [
            "# Stage 23: Converged Unpinned (`pin_r09=False`) #4980-Only 100-Orbit C4 Shuffled-Refit Control",
            "",
            f"Engine: `{engine}` | Constraints: `pin_r09=False` (zero Row-9 hints), `{restarts}` restarts x `{steps:,}` steps = `{restarts*steps:,}` steps per direction (`C4_CW` and `C4_CCW`, selecting strictly by `#4980` training score), `{n_trials}` trials per regime.",
            f"Real `#4980` converged fit: `train_o5={results['real_4980_train_o5']}`, `adj={results['real_4980_adj']}` -> blind `#4938` `o5={results['real_4938']['o5']}`, `m5_spaced={results['real_4938']['m5_spaced']}`, `r09_max={results['real_4938']['r09_max']}/5`.",
            "",
            "| Regime | Metric | Real #4938 | Ctrl Mean | Ctrl SD | Ctrl Max | z-score | ge/N | p_emp |",
            "|---|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for rname, rdata in results["regimes"].items():
            for mname in ("o5", "m5_spaced", "r09_max"):
                d = rdata[mname]
                lines.append(
                    f"| {rname} | {mname} | {d['real']} | {d['ctrl_mean']} | {d['ctrl_sd']} | "
                    f"{d['ctrl_max']} | {d['z_score']:+.2f} | {d['ge_count']}/{d['n_trials']} | {d['p_empirical']:.5f} |"
                )
        mpath.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        print(f"\nSaved {jpath} and {mpath}", flush=True)

    print(f"[DONE] Total elapsed: {time.time() - t0:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
