#!/usr/bin/env python3
"""Self-contained Stage 24 41-orbit C4_CCW turning-grille verifier & solver for piasecki1771.

Verifies the conflict-free 41-orbit C4_CCW border + Row-9 geometry (36 border orbits from
hand-verified R01/R02 across the unmasked pages + 5 interior #4980_p3 Row-9 spill orbits,
0 conflicts, hadj=0, vadj=0, G[8][0]==1).

- In --quick mode (<2s): verifies 41-orbit geometry + bundled key.tsv and prints exact
  o5 / m5_sp / sup on transcription_v26d.txt (and transcription_v16.txt).
- In default full mode (no flags, ~15-35s with Numba): runs deterministic oscillating-penalty
  tunneling SA over the 59 free interior orbits for both Fit A (#4980-only) and Fit B
  (joint 6-page) on transcription_v26d.txt and prints a Markdown comparison table against
  bundled key.tsv. Writes zero files unless --out is passed.

Usage (from repository root):
  python targets/piasecki1771/verification/stage24_c4_turning_grille.py --quick
  python targets/piasecki1771/verification/stage24_c4_turning_grille.py
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

try:
    from numba import njit, prange
    HAS_NUMBA = True
except Exception:
    HAS_NUMBA = False

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
sys.path.insert(0, str(HERE))

from stage22_polish_dp import (
    PUNCT_STRIP_OUTER,
    SyntaxScorer,
    build_v18_clean_lex,
    dp_superlinear,
    format_reading_tokens,
    read_text_lf,
    resolve_repo_root,
)

CHRON = (3, 0, 2, 1)
BOS = "niez"
P4980 = ["4980_p1", "4980_p2", "4980_p3", "4980_p4"]
P4938 = ["4938_p1", "4938_p2"]
PALL = P4980 + P4938
R01_P4 = [0, 1, 2, 0, 1, 0, 2, 0, 1, 2, 0, 2, 0, 3, 2, 0, 2, 0, 1, 3]
R02_P4 = [3, 2, 0, 1, 2, 1, 0, 2, 0, 1, 2, 0, 3, 2, 1, 2, 0, 2, 0, 2]
R09_SPILL = (2, 7, 9, 11, 14)
R09_NOSPILL = (3, 4, 5, 6, 10, 12, 13)


def ensure_pl1790_corpus(repo_root: Path) -> None:
    corp = repo_root / "lang" / "corpora" / "pl-1790.txt"
    if corp.is_file():
        return
    builder = repo_root / "lang" / "build_pl1790.py"
    if builder.is_file():
        subprocess.run([sys.executable, str(builder)], cwd=str(repo_root), check=True)


def make_ccw_orbits():
    orbs = []
    cell2orb = {}
    orb_r = np.zeros((100, 4), dtype=np.int32)
    orb_c = np.zeros((100, 4), dtype=np.int32)
    for r in range(10):
        for c in range(10):
            pts = [(r, c), (19 - c, r), (19 - r, 19 - c), (c, 19 - r)]
            oi = len(orbs)
            orbs.append(pts)
            for j, (rr, cc) in enumerate(pts):
                cell2orb[(rr, cc)] = (oi, j)
                orb_r[oi, j] = rr
                orb_c[oi, j] = cc
    return orbs, cell2orb, orb_r, orb_c


def build_41_orbit_constraints(orbs, cell2orb):
    allowed = np.ones((100, 4), dtype=np.int32)
    pinned = {}
    for r, row in ((0, R01_P4), (1, R02_P4)):
        for c, pid in enumerate(row):
            oi, j = cell2orb[(r, c)]
            s = (j - CHRON.index(pid)) % 4
            assert oi not in pinned or pinned[oi] == s
            pinned[oi] = s
    assert len(pinned) == 36
    G = [[-1] * 20 for _ in range(20)]
    for oi, s in pinned.items():
        for k in range(4):
            rr, cc = orbs[oi][(s + k) % 4]
            G[rr][cc] = CHRON[k]
    assert G[8][0] == 1
    assert sum(1 for r in range(20) for c in range(19) if G[r][c] != -1 and G[r][c] == G[r][c + 1]) == 0
    assert sum(1 for r in range(19) for c in range(20) if G[r][c] != -1 and G[r][c] == G[r + 1][c]) == 0

    k_fin = CHRON.index(1)
    for c in R09_SPILL:
        oi, j = cell2orb[(8, c)]
        s = (j - k_fin) % 4
        assert oi not in pinned or pinned[oi] == s
        pinned[oi] = s
    assert len(pinned) == 41

    for oi, s in pinned.items():
        allowed[oi, :] = 0
        allowed[oi, s] = 1
    for c in R09_NOSPILL:
        oi, j = cell2orb[(8, c)]
        if oi not in pinned:
            allowed[oi, (j - k_fin) % 4] = 0

    free_oids = np.array([oi for oi in range(100) if oi not in pinned], dtype=np.int32)
    assert len(free_oids) == 59
    return allowed, pinned, free_oids


def load_key(path: Path) -> list[list[int]]:
    g = []
    for ln in read_text_lf(path).splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("row\t"):
            continue
        g.append([int(x) for x in ln.split("\t")[1:21]])
    return g


def load_pages(path: Path) -> dict[str, list[list[str]]]:
    raw: dict[str, list[list[str]]] = {}
    for ln in read_text_lf(path).splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("{"):
            continue
        parts = ln.split("\t")
        if len(parts) < 21:
            continue
        doc_id, pname, _ = parts[0].split("_")
        raw.setdefault(f"{doc_id}_{pname}", []).append(["" if c.strip() == "_" else c.strip() for c in parts[1:21]])
    return raw


def encode_pages(norm_pages, alpha_idx):
    n = len(norm_pages)
    offsets = np.zeros((n, 20, 20), dtype=np.int32)
    lengths = np.zeros((n, 20, 20), dtype=np.int32)
    nrows = np.zeros(n, dtype=np.int32)
    buf = []
    for k, page in enumerate(norm_pages):
        nrows[k] = len(page)
        for r in range(len(page)):
            for c in range(20):
                offsets[k, r, c] = len(buf)
                cnt = 0
                for ch in page[r][c]:
                    if ch in alpha_idx:
                        buf.append(alpha_idx[ch])
                        cnt += 1
                lengths[k, r, c] = cnt
    return offsets, lengths, nrows, np.array(buf, dtype=np.int32)


def states_to_grid(orbs, states):
    g = [[0] * 20 for _ in range(20)]
    for oi, st in enumerate(states):
        for k in range(4):
            r, c = orbs[oi][(int(st) + k) % 4]
            g[r][c] = CHRON[k]
    return g


def grid_to_orbit_states(g, orbs):
    st = []
    for pts in orbs:
        vals = [g[r][c] for r, c in pts]
        st.append(vals.index(CHRON[0]))
    return st


if HAS_NUMBA:
    @njit(cache=False)
    def _eval_o5(grid, offsets, lengths, nrows, chars, lp_table, bos_ids, n_pages):
        A = 26
        A4 = 456976
        tot_lp = 0.0
        tot_n = 0
        for k in range(n_pages):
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
                                    idx = ctx * A + chars[off + j]
                                    tot_lp += lp_table[idx]
                                    ctx = idx % A4
                                    tot_n += 1
        return tot_lp / max(1, tot_n)

    @njit(cache=False)
    def _adj(grid):
        a = 0
        for r in range(20):
            for c in range(19):
                if grid[r, c] == grid[r, c + 1]:
                    a += 1
        return a

    @njit(parallel=True, cache=False)
    def _tunneling_sa_parallel(
        orb_r, orb_c, allowed, free_oids, offsets, lengths, nrows, chars, lp_table, bos_ids,
        n_pages, restarts, steps, seed_base
    ):
        chron = np.array([3, 0, 2, 1], dtype=np.int32)
        n_free = len(free_oids)
        out_states = np.zeros((restarts, 100), dtype=np.int32)
        out_o5 = np.full(restarts, -1e18, dtype=np.float64)
        out_adj = np.full(restarts, 999, dtype=np.int32)

        for rst in prange(restarts):
            np.random.seed(seed_base + rst * 97)
            states = np.zeros(100, dtype=np.int32)
            for oi in range(100):
                cnt = 0
                cands = np.zeros(4, dtype=np.int32)
                for s in range(4):
                    if allowed[oi, s] == 1:
                        cands[cnt] = s
                        cnt += 1
                states[oi] = cands[np.random.randint(0, cnt)]

            grid = np.zeros((20, 20), dtype=np.int32)
            for oi in range(100):
                st = states[oi]
                for k in range(4):
                    j = (st + k) & 3
                    grid[orb_r[oi, j], orb_c[oi, j]] = chron[k]

            cur_o5 = _eval_o5(grid, offsets, lengths, nrows, chars, lp_table, bos_ids, n_pages)
            cur_adj = _adj(grid)
            best_o5_0 = -1e18
            best_st_0 = states.copy()
            best_adj_any = cur_adj
            best_o5_any = cur_o5
            best_st_any = states.copy()

            t_start = 0.04
            t_end = 0.0003
            ratio = (t_end / t_start) ** (1.0 / max(1, steps - 1))
            T = t_start

            for step in range(steps):
                frac = step / max(1, steps - 1)
                if frac > 0.85:
                    lam = 0.050
                else:
                    lam = 0.002 + 0.040 * (0.5 - 0.5 * math.cos(12.0 * math.pi * frac))
                cur_obj = cur_o5 - lam * cur_adj

                oi = free_oids[np.random.randint(0, n_free)]
                old_s = states[oi]
                new_s = (old_s + 1 + np.random.randint(0, 3)) & 3
                if allowed[oi, new_s] == 0:
                    T *= ratio
                    continue

                states[oi] = new_s
                for k in range(4):
                    j = (new_s + k) & 3
                    grid[orb_r[oi, j], orb_c[oi, j]] = chron[k]

                no5 = _eval_o5(grid, offsets, lengths, nrows, chars, lp_table, bos_ids, n_pages)
                nadj = _adj(grid)
                diff = (no5 - lam * nadj) - cur_obj
                if diff >= 0.0 or np.random.random() < math.exp(diff / T):
                    cur_o5 = no5
                    cur_adj = nadj
                    if nadj == 0 and no5 > best_o5_0:
                        best_o5_0 = no5
                        best_st_0 = states.copy()
                    if nadj < best_adj_any or (nadj == best_adj_any and no5 > best_o5_any):
                        best_adj_any = nadj
                        best_o5_any = no5
                        best_st_any = states.copy()
                else:
                    states[oi] = old_s
                    for k in range(4):
                        j = (old_s + k) & 3
                        grid[orb_r[oi, j], orb_c[oi, j]] = chron[k]
                T *= ratio

            if best_o5_0 > -1e17:
                out_states[rst] = best_st_0
                out_o5[rst] = best_o5_0
                out_adj[rst] = 0
            else:
                out_states[rst] = best_st_any
                out_o5[rst] = best_o5_any
                out_adj[rst] = best_adj_any
        return out_states, out_o5, out_adj


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify & reproduce Stage 24 41-orbit C4_CCW turning grille.")
    ap.add_argument("--quick", action="store_true", help="Fast smoke test verifying 41-orbit geometry + bundled key.tsv")
    ap.add_argument("--restarts", type=int, default=12, help="SA restarts in full mode (default: 12)")
    ap.add_argument("--steps", type=int, default=12000, help="SA steps per restart in full mode (default: 12000)")
    ap.add_argument("--repo-root", type=str, default=None, help="Path to cyphersolver repo root")
    ap.add_argument("--out", type=str, default=None, help="Optional JSON output path (writes nothing if omitted)")
    args = ap.parse_args()

    t0 = time.time()
    repo_root = resolve_repo_root(args.repo_root)
    ensure_pl1790_corpus(repo_root)
    sys.path.insert(0, str(repo_root))
    from lang import lm

    orbs, cell2orb, orb_r, orb_c = make_ccw_orbits()
    allowed, pinned, free_oids = build_41_orbit_constraints(orbs, cell2orb)
    g_key = load_key(TARGET_DIR / "key.tsv")
    counts = [sum(1 for r in range(20) for c in range(20) if g_key[r][c] == p) for p in range(4)]
    hadj = sum(1 for r in range(20) for c in range(19) if g_key[r][c] == g_key[r][c + 1])
    vadj = sum(1 for r in range(19) for c in range(20) if g_key[r][c] == g_key[r + 1][c])
    c4_ok = sum(4 for pts in orbs if len({g_key[r][c] for r, c in pts}) == 4)
    assert counts == [100, 100, 100, 100] and hadj == 0 and vadj == 0 and c4_ok == 400
    key_orbits = grid_to_orbit_states(g_key, orbs)

    m5 = lm.load("pl-1790", order=5, spaces=False)
    tpath = TARGET_DIR / ("transcription_v26d.txt" if (TARGET_DIR / "transcription_v26d.txt").is_file() else "transcription_v16.txt")
    raw = load_pages(tpath)
    norms = {k: [[lm.norm(c, "modern", spaces=False) if c else "" for c in row] for row in blk] for k, blk in raw.items()}

    def eval_o5(g, pkeys, nrm=norms):
        lp, nch = 0.0, 0
        for k in pkeys:
            blkm = nrm[k]
            for pid in range(4):
                s = BOS + "".join(blkm[r][c] for r in range(len(blkm)) for c in range(20) if g[r][c] == pid and blkm[r][c])
                idx = m5.encode(s)
                if len(idx) > 4:
                    lp += float(m5.score_idx(idx))
                    nch += len(idx) - 4
        return lp / max(1, nch)

    if args.quick:
        o5_80 = eval_o5(g_key, P4980)
        o5_38 = eval_o5(g_key, P4938)
        msg = (
            f"[OK] Verified 41-orbit C4_CCW geometry & key.tsv (400/400 C4, counts={counts}, hadj={hadj}, vadj={vadj}) | "
            f"{tpath.name}: #4980 o5={o5_80:.4f}, #4938 o5={o5_38:.4f}"
        )
        v16p = TARGET_DIR / "transcription_v16.txt"
        if v16p.is_file() and v16p != tpath:
            raw16 = load_pages(v16p)
            n16 = {k: [[lm.norm(c, "modern", spaces=False) if c else "" for c in row] for row in blk] for k, blk in raw16.items()}
            msg += f" | transcription_v16.txt: #4980 o5={eval_o5(g_key, P4980, n16):.4f}, #4938 o5={eval_o5(g_key, P4938, n16):.4f}"
        print(f"{msg} ({time.time()-t0:.1f}s)", flush=True)
        return 0

    assert HAS_NUMBA, "Full mode requires numba for fast parallel JIT SA (use --quick without numba)."
    lex = build_v18_clean_lex(repo_root)
    syn = SyntaxScorer(repo_root, lm)

    def eval_full(g, pkeys, raw_map=raw, nrm_map=norms):
        o5 = eval_o5(g, pkeys, nrm_map)
        sp_lp = sp_n = sup_tc = tc = 0.0
        for k in pkeys:
            blk = raw_map[k]
            toks = [blk[r][c] for pid in CHRON for r in range(len(blk)) for c in range(20) if g[r][c] == pid and blk[r][c]]
            tci = sum(len(t.strip(PUNCT_STRIP_OUTER + "-")) for t in toks)
            sup_m, _, joined = dp_superlinear(toks, lex)
            sup_tc += sup_m * tci
            tc += tci
            s_lp, s_n, _, _ = syn.score_text_syntax(format_reading_tokens(joined), fast=True)
            sp_lp += s_lp
            sp_n += s_n
        return o5, sp_lp / max(1.0, sp_n), sup_tc / max(1.0, tc)

    bos_ids = np.array([m5.index[c] for c in BOS], dtype=np.int32)
    lp_table = m5.lp.astype(np.float32)

    def run_fit(pkeys, seed_base):
        off, ln, nr, ch = encode_pages([norms[k] for k in pkeys], m5.index)
        sts, o5s, adjs = _tunneling_sa_parallel(
            orb_r, orb_c, allowed, free_oids, off, ln, nr, ch, lp_table, bos_ids,
            len(pkeys), args.restarts, args.steps, seed_base
        )
        best_i = int(np.lexsort((-o5s, adjs))[0])
        g = states_to_grid(orbs, sts[best_i])
        return g, grid_to_orbit_states(g, orbs), int(adjs[best_i])

    g_a, orb_a, adj_a = run_fit(P4980, 2401)
    g_b, orb_b, adj_b = run_fit(PALL, 2499)

    rows_out = []
    v16p = TARGET_DIR / "transcription_v16.txt"
    if v16p.is_file():
        raw16 = load_pages(v16p)
        n16 = {k: [[lm.norm(c, "modern", spaces=False) if c else "" for c in row] for row in blk] for k, blk in raw16.items()}
        o80_16, m80_16, s80_16 = eval_full(g_key, P4980, raw16, n16)
        o38_16, m38_16, s38_16 = eval_full(g_key, P4938, raw16, n16)
        rows_out.append(("Bundled `key.tsv` on unedited `v16`", "Post-holdout 41-orbit", hadj, 100, o80_16, m80_16, s80_16, o38_16, m38_16, s38_16))
    for label, train_s, g, orb_s, adj_v in [
        ("Bundled `key.tsv` on `v26d`", "Post-holdout 41-orbit", g_key, key_orbits, hadj),
        ("Fit A (`C4_CCW`, 41-orbit pin, `v26d`)", "`#4980` only", g_a, orb_a, adj_a),
        ("Fit B (`C4_CCW`, 41-orbit pin, `v26d`)", "Joint 6-page", g_b, orb_b, adj_b),
    ]:
        o80, m80, s80 = eval_full(g, P4980)
        o38, m38, s38 = eval_full(g, P4938)
        agr = sum(1 for a, b in zip(orb_s, key_orbits) if a == b)
        rows_out.append((label, train_s, adj_v, agr, o80, m80, s80, o38, m38, s38))

    ab_agr = sum(1 for a, b in zip(orb_a, orb_b) if a == b)
    print(f"Stage 24 41-orbit C4_CCW Full Reproduction on `{tpath.name}` (restarts={args.restarts}, steps={args.steps}):")
    print("| Model | Training Data | Adj | Orbits vs key.tsv | #4980 o5 | #4980 m5_sp | #4980 sup | #4938 o5 | #4938 m5_sp | #4938 sup |")
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for label, train_s, adj_v, agr, o80, m80, s80, o38, m38, s38 in rows_out:
        print(f"| {label} | {train_s} | {adj_v} | {agr}/100 | {o80:.4f} | {m80:.4f} | {s80:.4f} | {o38:.4f} | {m38:.4f} | {s38:.4f} |")
    print(f"Fit A vs Fit B orbit agreement: {ab_agr}/100 | Elapsed: {time.time()-t0:.1f}s", flush=True)

    if args.out:
        Path(args.out).write_text(
            json.dumps({"transcription": tpath.name, "fit_a_vs_b_orbits": ab_agr, "rows": rows_out}, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
