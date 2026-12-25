#!/usr/bin/env python3
"""Independent verification of the piasecki1771 Stage 24 C4_CCW turning grille (key.tsv).

Uses only numpy and the repository's `lang.lm` (pl-modern order-4 unspaced model)
to verify:
  1. Physical C4_CCW geometry of key.tsv (400/400 orbit cells, [100]*4, 0 adj).
  2. Statistical separation of key.tsv vs. matched random C4_CCW turning grilles
     and within-row column permutations on unedited v16 (#4980+#4938) and blind4
     (#4937+#4939+#4679+#4681 first-pass grids).
  3. Single-orbit perturbation audit (100 orbits x 3 rotations = 300 tests) checking
     whether any alternate rotation improves BOTH v16 and blind4 simultaneously.
  4. Non-C4 single-cell defect audit (400 cells x 3 alternate passes = 1,200 tests)
     checking whether any cell reassignment improves BOTH v16 and blind4.

Run from the repository root:
    python -B targets/piasecki1771/verify_grille.py
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from lang import lm

CHRON = np.array([3, 0, 2, 1], dtype=np.int32)
BLIND_FILES = (
    "transcription_4937_blind.txt",
    "transcription_4939_blind.txt",
    "transcription_4679_blind.txt",
    "transcription_4681_blind.txt",
)
SEED = 20261221
N_CTRL = 500


def load_key(path: Path) -> np.ndarray:
    rows = [
        [int(x) for x in ln.split("\t")[1:21]]
        for ln in path.read_text(encoding="utf-8").splitlines()
        if ln.startswith("R")
    ]
    g = np.array(rows, dtype=np.int32)
    assert g.shape == (20, 20), g.shape
    return g


def fold_cell(tok: str) -> str:
    s = tok.strip()
    if s in ("", "_", "[del]", "[blank]"):
        return ""
    s = s.replace("ł", "l").replace("Ł", "L").lower()
    s = unicodedata.normalize("NFD", s)
    return re.sub(r"[^a-z]", "", s)


def load_pages(paths: list[Path]) -> dict[str, list[list[str]]]:
    pages: dict[str, list[list[str]]] = {}
    for p in paths:
        for ln in p.read_text(encoding="utf-8").splitlines():
            s = ln.strip()
            if not s or s.startswith(("#", "{")):
                continue
            parts = s.split("\t")
            if len(parts) < 21:
                continue
            doc, pn, _ = parts[0].split("_")
            pages.setdefault(f"{doc}_{pn}", []).append([fold_cell(c) for c in parts[1:21]])
    return pages


def make_ccw_orbits() -> list[list[tuple[int, int]]]:
    return [
        [(r, c), (19 - c, r), (19 - r, 19 - c), (c, 19 - r)]
        for r in range(10)
        for c in range(10)
    ]


def encode_pages(pages: dict[str, list[list[str]]]):
    """Encode pages into flat int32 cell arrays for fast vectorized scoring."""
    items = []
    for pn in sorted(pages):
        p = pages[pn]
        nrows = len(p)
        vals = [p[r][c] for r in range(nrows) for c in range(20)]
        max_len = max((len(v) for v in vals), default=0)
        mat = np.full((len(vals), max_len), -1, dtype=np.int32)
        for idx, s in enumerate(vals):
            for j, ch in enumerate(s):
                mat[idx, j] = ord(ch) - 97
        items.append((pn, nrows, mat))
    return items


def score_grid(grid: np.ndarray, encoded, table: np.ndarray) -> float:
    rank = np.argsort(CHRON)[grid.ravel()]
    tot = 0.0
    cnt = 0
    for _pn, nrows, mat in encoded:
        n = nrows * 20
        order = np.argsort(rank[:n], kind="stable")
        x = mat[order]
        seq = x[x >= 0]
        if seq.size < 4:
            continue
        code = ((seq[:-3] * 26 + seq[1:-2]) * 26 + seq[2:-1]) * 26 + seq[3:]
        tot += float(table[code].sum())
        cnt += code.size
    return tot / max(1, cnt)


def score_grid_batch(ranks: np.ndarray, encoded, table: np.ndarray) -> np.ndarray:
    """Vectorized batch scoring for matched null controls."""
    b = ranks.shape[0]
    tots = np.zeros(b, dtype=np.float64)
    cnts = np.zeros(b, dtype=np.int64)
    for _pn, nrows, mat in encoded:
        n = nrows * 20
        order = np.argsort(ranks[:, :n], axis=1, kind="stable")
        x = mat[order]
        # Every row of x has the exact same total valid letters per page.
        seq = x[x >= 0].reshape(b, -1)
        if seq.shape[1] < 4:
            continue
        code = ((seq[:, :-3] * 26 + seq[:, 1:-2]) * 26 + seq[:, 2:-1]) * 26 + seq[:, 3:]
        tots += table[code].sum(axis=1)
        cnts += code.shape[1]
    return tots / np.maximum(1, cnts)


def main() -> int:
    g = load_key(HERE / "key.tsv")
    table = lm.load("pl-modern", order=4, spaces=False).lp

    # 1. Geometry audit
    counts = [int((g == p).sum()) for p in range(4)]
    hadj = int((g[:, :-1] == g[:, 1:]).sum())
    vadj = int((g[:-1, :] == g[1:, :]).sum())
    ccw_ok = all(np.array_equal(np.rot90(g == 3, i), g == int(CHRON[i])) for i in range(4))
    orbs = make_ccw_orbits()
    c4_cells = sum(4 for pts in orbs if len({int(g[r, c]) for r, c in pts}) == 4)
    print(f"GEOMETRY: counts={counts}, hadj={hadj}, vadj={vadj}, c4_cells={c4_cells}/400, strict_C4_CCW={ccw_ok}")
    assert counts == [100, 100, 100, 100] and hadj == 0 and vadj == 0 and ccw_ok

    # 2. Load corpora
    enc_v16 = encode_pages(load_pages([HERE / "transcription_v16.txt"]))
    enc_v26 = encode_pages(load_pages([HERE / "transcription_v26d.txt"]))
    enc_v27 = encode_pages(load_pages([HERE / "transcription_v27.txt"]))
    enc_b4 = encode_pages(load_pages([HERE / fn for fn in BLIND_FILES]))

    base_v16 = score_grid(g, enc_v16, table)
    base_v26 = score_grid(g, enc_v26, table)
    base_v27 = score_grid(g, enc_v27, table)
    base_b4 = score_grid(g, enc_b4, table)
    print(f"SCORES (pl-modern o4 ns): v16={base_v16:.5f}  v26d={base_v26:.5f}  v27={base_v27:.5f}  blind4={base_b4:.5f}")

    # 3. Matched controls (N=500 random consecutive C4_CCW & within-row permutations)
    rng = np.random.default_rng(SEED)
    rank_key = np.argsort(CHRON)[g.ravel()]
    orb_idx = np.array([[r * 20 + c for r, c in pts] for pts in orbs], dtype=np.int32)

    print(f"\nMATCHED CONTROLS (N={N_CTRL}, seed={SEED}):")
    for ctrl_name in ("random_C4_CCW", "within_row_perm"):
        ranks = np.empty((N_CTRL, 400), dtype=np.int32)
        if ctrl_name == "random_C4_CCW":
            phases = rng.integers(0, 4, size=(N_CTRL, 100, 1))
            ranks[:, orb_idx] = (phases + np.arange(4)) % 4
        else:
            for i in range(N_CTRL):
                rg = np.empty_like(g)
                for r in range(20):
                    rg[r] = rng.permutation(g[r])
                ranks[i] = np.argsort(CHRON)[rg.ravel()]
        for ds_name, enc, real in (("v16", enc_v16, base_v16), ("blind4", enc_b4, base_b4)):
            vals = []
            for j in range(0, N_CTRL, 50):
                vals.append(score_grid_batch(ranks[j : j + 50], enc, table))
            arr = np.concatenate(vals)
            z = (real - arr.mean()) / arr.std()
            ge = int(np.count_nonzero(arr >= real))
            print(f"  {ctrl_name:16s} {ds_name:6s}: real={real:.5f}  mean={arr.mean():.5f}  sd={arr.std():.5f}  max={arr.max():.5f}  z={z:+.2f}  ge={ge}/{N_CTRL}")

    # 4. Single-orbit perturbation audit (100 orbits x 3 rotations = 300)
    orb_both = []
    for oi, pts in enumerate(orbs):
        cur_vals = [int(g[r, c]) for r, c in pts]
        cur_s = cur_vals.index(int(CHRON[0]))
        for ns in range(4):
            if ns == cur_s:
                continue
            tg = g.copy()
            for k in range(4):
                r, c = pts[(ns + k) % 4]
                tg[r, c] = CHRON[k]
            d16 = score_grid(tg, enc_v16, table) - base_v16
            if d16 <= 0:
                continue
            db4 = score_grid(tg, enc_b4, table) - base_b4
            if db4 > 0:
                orb_both.append((oi, pts[0], cur_s, ns, d16, db4))
    print(f"\nORBIT PERTURBATIONS (300 tests): improving BOTH v16 AND blind4 = {len(orb_both)}/300")
    for oi, p0, cs, ns, d16, db4 in orb_both[:10]:
        print(f"  orb {oi:02d} {p0} {cs}->{ns}: dv16={d16:+.5f}  dblind4={db4:+.5f}")

    # 5. Non-C4 single-cell mask defect audit (400 cells x 3 alternate passes = 1,200)
    cell_both = []
    for r in range(20):
        for c in range(20):
            cur = int(g[r, c])
            for np_id in range(4):
                if np_id == cur:
                    continue
                tg = g.copy()
                tg[r, c] = np_id
                d16 = score_grid(tg, enc_v16, table) - base_v16
                if d16 <= 0:
                    continue
                db4 = score_grid(tg, enc_b4, table) - base_b4
                if db4 > 0:
                    cell_both.append((r + 1, c + 1, cur, np_id, d16, db4))
    cell_both.sort(key=lambda x: -(x[4] + x[5]))
    print(f"NON-C4 SINGLE-CELL DEFECTS (1,200 tests): improving BOTH v16 AND blind4 = {len(cell_both)}/1200")
    for r, c, cur, np_id, d16, db4 in cell_both[:10]:
        print(f"  R{r:02d}c{c:02d} {cur}->{np_id}: dv16={d16:+.5f}  dblind4={db4:+.5f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
