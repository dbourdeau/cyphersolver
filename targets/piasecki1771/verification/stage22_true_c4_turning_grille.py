#!/usr/bin/env python3
"""Self-contained Stage 22 physical 4-position turning-grille fitter for piasecki1771.

Fits 100-orbit (400/400 orbit cells, exact [100,100,100,100] cutouts) 90-degree C4
and Klein-4 V4 turning grilles STRICTLY on #4980 alone (0 lookahead at #4938),
then evaluates one-shot blindly on unseen #4938.

Usage (from repository root):
  python targets/piasecki1771/verification/stage22_true_c4_turning_grille.py --quick
  python targets/piasecki1771/verification/stage22_true_c4_turning_grille.py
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
    PUNCT_STRIP_OUTER,
    SyntaxScorer,
    build_v18_clean_lex,
    dp_superlinear,
    format_reading_tokens,
    read_text_lf,
    resolve_repo_root,
)

BOS = "niez"
P4980 = ["4980_p1", "4980_p2", "4980_p3", "4980_p4"]
P4938 = ["4938_p1", "4938_p2"]
CHRON = (3, 0, 2, 1)
FINAL_PASS = 1
PIN_R09_4980 = frozenset({0, 2, 7, 9, 11, 14})


def parse_transcription(path: Path) -> dict[str, list[list[str]]]:
    raw: dict[str, list[list[str]]] = {}
    for ln in read_text_lf(path).splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("{"):
            continue
        parts = ln.split("\t")
        if len(parts) < 21:
            continue
        doc_id, pname, _ = parts[0].split("_")
        raw.setdefault(f"{doc_id}_{pname}", []).append(
            ["" if c.strip() == "_" else c.strip() for c in parts[1:21]]
        )
    return raw


def load_key_tsv(path: Path) -> list[list[int]]:
    g: list[list[int]] = []
    for ln in read_text_lf(path).splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("row\t"):
            continue
        parts = ln.split("\t")
        g.append([int(x) for x in parts[1:21]])
    return g


def make_orbits(kind: str) -> list[list[tuple[int, int]]]:
    orbs = []
    for r in range(10):
        for c in range(10):
            if kind == "C4_CCW":
                orbs.append([(r, c), (19 - c, r), (19 - r, 19 - c), (c, 19 - r)])
            elif kind == "C4_CW":
                orbs.append([(r, c), (c, 19 - r), (19 - r, 19 - c), (19 - c, r)])
            elif kind == "V4":
                orbs.append([(r, c), (r, 19 - c), (19 - r, 19 - c), (19 - r, c)])
            else:
                raise ValueError(kind)
    return orbs


def states_to_grid(orbs: list[list[tuple[int, int]]], states: list[int]) -> list[list[int]]:
    g = [[0] * 20 for _ in range(20)]
    for orb, st in zip(orbs, states):
        for j, (r, c) in enumerate(orb):
            g[r][c] = CHRON[(j - st) % 4]
    return g


def adj_count(g: list[list[int]]) -> int:
    return sum(1 for r in range(20) for c in range(19) if g[r][c] == g[r][c + 1])


def pass_counts(g: list[list[int]]) -> list[int]:
    cnt = [0, 0, 0, 0]
    for r in range(20):
        for c in range(20):
            cnt[g[r][c]] += 1
    return cnt


def count_c4_orbit_cells(g: list[list[int]]) -> int:
    ok = 0
    for r in range(10):
        for c in range(10):
            vals = {g[r][c], g[c][19 - r], g[19 - r][19 - c], g[19 - c][r]}
            if len(vals) == 4:
                ok += 4
    return ok


def count_v4_orbit_cells(g: list[list[int]]) -> int:
    ok = 0
    for r in range(10):
        for c in range(10):
            vals = {g[r][c], g[r][19 - c], g[19 - r][19 - c], g[19 - r][c]}
            if len(vals) == 4:
                ok += 4
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description="Fit #4980-only C4 and V4 physical turning grilles.")
    ap.add_argument("--quick", action="store_true", help="Fast smoke test (1 restart x 200 steps, 3 variants)")
    ap.add_argument("--restarts", type=int, default=12, help="SA restarts per variant (default: 12)")
    ap.add_argument("--steps", type=int, default=12000, help="SA steps per restart (default: 12000)")
    ap.add_argument("--repo-root", type=str, default=None, help="Path to cyphersolver repo root")
    ap.add_argument("--out", type=str, default=None, help="Optional output JSON path (writes nothing if omitted)")
    args = ap.parse_args()

    t0 = time.time()
    repo_root = resolve_repo_root(args.repo_root)
    sys.path.insert(0, str(repo_root))
    from lang import lm

    m5 = lm.load("pl-1790", order=5, spaces=False)
    lex = build_v18_clean_lex(repo_root)
    syn = SyntaxScorer(repo_root, lm)

    raw = parse_transcription(TARGET_DIR / "transcription_v16.txt")
    norms_m = {
        k: [[lm.norm(c, "modern", spaces=False) if c else "" for c in row] for row in blk]
        for k, blk in raw.items()
    }

    def score_o5(g: list[list[int]], pages: list[str], P: int = 4) -> float:
        lp = 0.0
        nch = 0
        for k in pages:
            blkm = norms_m[k]
            R = len(blkm)
            for pid in range(P):
                s = BOS + "".join(
                    blkm[r][c] for r in range(R) for c in range(20) if g[r][c] == pid and blkm[r][c]
                )
                idx = m5.encode(s)
                if len(idx) > 4:
                    lp += float(m5.score_idx(idx))
                    nch += len(idx) - 4
        return lp / max(1, nch)

    def score_full_metrics(g: list[list[int]], pages: list[str], P: int = 4):
        o5 = score_o5(g, pages, P=P)
        sp_lp = sp_n = sup_tc = rec_tc = tc = cw = holes = 0.0
        for k in pages:
            blk = raw[k]
            R = len(blk)
            order = CHRON if P == 4 else tuple(range(P))
            toks = [blk[r][c] for pid in order for r in range(R) for c in range(20) if g[r][c] == pid and blk[r][c]]
            tci = sum(len(t.strip(PUNCT_STRIP_OUTER + "-")) for t in toks)
            sup_m, cov, joined = dp_superlinear(toks, lex)
            joined = format_reading_tokens(joined)
            ws = joined.split()
            cw += len(ws)
            holes += sum(1 for w in ws if "[?" in w)
            sup_tc += sup_m * tci
            rec_tc += cov * tci
            tc += tci
            a, b, _, _ = syn.score_text_syntax(joined, fast=True)
            sp_lp += a
            sp_n += b
        return {
            "o5": round(o5, 4),
            "m5_spaced": round(sp_lp / max(1, sp_n), 4),
            "sup": round(sup_tc / max(1, tc), 4),
            "cov": round(rec_tc / max(1, tc), 4),
            "rs_lex": round((cw - holes) / max(1, cw), 4),
        }

    def fit_orbit_grille_4980(kind: str, pin_r09: bool, restarts: int, steps: int, seed: int, polish: bool):
        orbs = make_orbits(kind)
        pinned: dict[int, int] = {}
        if pin_r09:
            fp_idx = CHRON.index(FINAL_PASS)
            for oid, orb in enumerate(orbs):
                for j, (r, c) in enumerate(orb):
                    if r == 8 and c in PIN_R09_4980:
                        pinned[oid] = (j - fp_idx) % 4

        free_oids = [o for o in range(100) if o not in pinned]
        rng = random.Random(seed)
        best_overall = (-1e9, None, None)

        for _ in range(restarts):
            states = [pinned[o] if o in pinned else rng.randrange(4) for o in range(100)]
            g = states_to_grid(orbs, states)
            cur_o5 = score_o5(g, P4980, P=4)
            cur_adj = adj_count(g)
            cur_obj = cur_o5 - 0.004 * cur_adj
            if cur_obj > best_overall[0]:
                best_overall = (cur_obj, states[:], [row[:] for row in g])

            t_start, t_end = 0.04, 0.0005
            ratio = (t_end / t_start) ** (1.0 / max(1, steps - 1))
            T = t_start
            for _ in range(steps):
                if rng.random() < 0.80:
                    o = rng.choice(free_oids)
                    old_s = states[o]
                    new_s = (old_s + rng.randint(1, 3)) % 4
                    states[o] = new_s
                    for j, (r, c) in enumerate(orbs[o]):
                        g[r][c] = CHRON[(j - new_s) % 4]
                    no5 = score_o5(g, P4980, P=4)
                    nadj = adj_count(g)
                    nobj = no5 - 0.004 * nadj
                    if nobj >= cur_obj or rng.random() < math.exp((nobj - cur_obj) / T):
                        cur_obj, cur_o5, cur_adj = nobj, no5, nadj
                        if cur_obj > best_overall[0]:
                            best_overall = (cur_obj, states[:], [row[:] for row in g])
                    else:
                        states[o] = old_s
                        for j, (r, c) in enumerate(orbs[o]):
                            g[r][c] = CHRON[(j - old_s) % 4]
                else:
                    o1, o2 = rng.sample(free_oids, 2)
                    s1, s2 = states[o1], states[o2]
                    if s1 == s2:
                        T *= ratio
                        continue
                    states[o1], states[o2] = s2, s1
                    for j, (r, c) in enumerate(orbs[o1]):
                        g[r][c] = CHRON[(j - s2) % 4]
                    for j, (r, c) in enumerate(orbs[o2]):
                        g[r][c] = CHRON[(j - s1) % 4]
                    no5 = score_o5(g, P4980, P=4)
                    nadj = adj_count(g)
                    nobj = no5 - 0.004 * nadj
                    if nobj >= cur_obj or rng.random() < math.exp((nobj - cur_obj) / T):
                        cur_obj, cur_o5, cur_adj = nobj, no5, nadj
                        if cur_obj > best_overall[0]:
                            best_overall = (cur_obj, states[:], [row[:] for row in g])
                    else:
                        states[o1], states[o2] = s1, s2
                        for j, (r, c) in enumerate(orbs[o1]):
                            g[r][c] = CHRON[(j - s1) % 4]
                        for j, (r, c) in enumerate(orbs[o2]):
                            g[r][c] = CHRON[(j - s2) % 4]
                T *= ratio

        _, best_st, best_g = best_overall
        if polish:
            def polish_obj(gr):
                m = score_full_metrics(gr, P4980, P=4)
                return m["o5"] + 0.50 * m["m5_spaced"] + 0.25 * m["sup"] - 0.003 * adj_count(gr)

            cur_p = polish_obj(best_g)
            for o in free_oids:
                os_ = best_st[o]
                bv = os_
                for ns in range(4):
                    if ns == os_:
                        continue
                    for j, (r, c) in enumerate(orbs[o]):
                        best_g[r][c] = CHRON[(j - ns) % 4]
                    val = polish_obj(best_g)
                    if val > cur_p + 1e-6:
                        cur_p = val
                        bv = ns
                best_st[o] = bv
                for j, (r, c) in enumerate(orbs[o]):
                    best_g[r][c] = CHRON[(j - bv) % 4]

        m4980 = score_full_metrics(best_g, P4980, P=4)
        m4938 = score_full_metrics(best_g, P4938, P=4)
        print(
            f"[{kind} pin_r09={pin_r09}] #4980 o5={m4980['o5']:.4f} m5s={m4980['m5_spaced']:.4f} adj={adj_count(best_g)} | "
            f"BLIND #4938 o5={m4938['o5']:.4f} m5s={m4938['m5_spaced']:.4f} sup={m4938['sup']:.4f}",
            flush=True,
        )
        return {
            "kind": kind,
            "pin_r09": pin_r09,
            "adj": adj_count(best_g),
            "counts": pass_counts(best_g),
            "c4_orbit_cells": count_c4_orbit_cells(best_g),
            "v4_orbit_cells": count_v4_orbit_cells(best_g),
            "train_4980": m4980,
            "blind_4938": m4938,
            "grid": best_g,
        }

    restarts = 1 if args.quick else args.restarts
    steps = 200 if args.quick else args.steps
    polish = not args.quick
    mode = "QUICK SMOKE TEST" if args.quick else "FULL REPRODUCTION"
    print(f"=== FITTING TRUE #4980-ONLY 4-POSITION TURNING GRILLES ({mode}, restarts={restarts}, steps={steps}) ===", flush=True)

    if args.quick:
        variants = [("C4_CW", False, 2201), ("C4_CW", True, 2203), ("V4", False, 2205)]
    else:
        variants = [
            ("C4_CW", False, 2201), ("C4_CCW", False, 2202),
            ("C4_CW", True, 2203), ("C4_CCW", True, 2204),
            ("V4", False, 2205), ("V4", True, 2206),
        ]

    fitted = [fit_orbit_grille_4980(k, p, restarts, steps, s, polish) for k, p, s in variants]

    # Score bundled key.tsv and frozen v1 P=3 for reference
    g_v1 = json.loads(read_text_lf(HERE / "grille_4980_v1.json"))["grid"]
    g_key = load_key_tsv(TARGET_DIR / "key.tsv")
    m_v1_80 = score_full_metrics(g_v1, P4980, P=3)
    m_v1_38 = score_full_metrics(g_v1, P4938, P=3)
    m_k_80 = score_full_metrics(g_key, P4980, P=4)
    m_k_38 = score_full_metrics(g_key, P4938, P=4)
    print(
        f"[Bundled key.tsv] C4={count_c4_orbit_cells(g_key)}/400 counts={pass_counts(g_key)} adj={adj_count(g_key)} | "
        f"#4980 o5={m_k_80['o5']:.4f} | BLIND #4938 o5={m_k_38['o5']:.4f} m5s={m_k_38['m5_spaced']:.4f} sup={m_k_38['sup']:.4f}",
        flush=True,
    )
    print(
        f"[Frozen v1 P=3] #4980 o5={m_v1_80['o5']:.4f} | BLIND #4938 o5={m_v1_38['o5']:.4f} m5s={m_v1_38['m5_spaced']:.4f}",
        flush=True,
    )

    if args.out:
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(
            json.dumps({"mode": mode, "restarts": restarts, "steps": steps, "variants": fitted}, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        print(f"Wrote {out_p}", flush=True)

    print(f"[DONE] Elapsed: {time.time() - t0:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
