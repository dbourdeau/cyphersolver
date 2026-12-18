#!/usr/bin/env python3
"""Pure-Python-stdlib, zero-disk-write, CRLF-safe exhaustive 26^4 (456,976) four-row
search and control suite for obregon1916_calles (#5774, FAPECFT inv. 81 fol. 35, 10 May 1916).

Uses ONLY relative bundled files (transcription.txt, key.tsv, verification/lexicon_es_v1.txt).
Zero third-party imports, zero writes to disk by default (optional --out-json PATH).

Usage:
    python reproduce_controls.py                  # exhaustive 26^4 on #5774 + 20 full/row shuffles + 20 controls
    python reproduce_controls.py --full           # exhaustive 26^4 on #5774 + 200 full/row shuffles + 20 controls
    python reproduce_controls.py --out-json P     # optionally write JSON summary to P
"""

from __future__ import annotations

import json
import math
import pathlib
import random
import re
import statistics
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ALPHA = "abcdefghijklmnopqrstuvwxyz"

# 20 period-matched May 1916 Mexican Constitutionalist Spanish telegram controls
# (each 29 letters, split 13 + 16 to match #5774's exact two-run structure)
CONTROLS_1916 = [
    ("faltademunici", "onesparalasfuerz"),
    ("ordenemarchar", "inmediatamenteas"),
    ("tropasdelnort", "eavanzanhaciason"),
    ("gobiernodelca", "rranzadisponeque"),
    ("comuniquesepo", "rtelefrafourgenc"),
    ("generalcalles", "informaquefuerza"),
    ("situacionenla", "fronteracontinua"),
    ("necesitamosma", "sparqueyarmament"),
    ("envienrefuerz", "osalaestaciondes"),
    ("mensajerecibi", "doenteradodesuco"),
    ("comandanciami", "litarordenasalid"),
    ("expedicionpun", "itivapermaneceen"),
    ("caballeriasal", "emananaalprimero"),
    ("secretariadeg", "uerraymarinaapro"),
    ("guarniciondea", "guaprietanecesit"),
    ("informeustedc", "onurgenciasobree"),
    ("batallondesal", "idaestalistopara"),
    ("provisionesde", "guerraseranenvia"),
    ("jefeoperacion", "esesperanuevasor"),
    ("coronelinform", "aquelostrenessal"),
]


def read_lf(path: pathlib.Path) -> str:
    return path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")


def load_runs() -> list[list[int]]:
    runs: list[list[int]] = []
    for raw in read_lf(HERE / "transcription.txt").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        for part in re.split(r"(\{[^}]*\})", s):
            part = part.strip()
            if not part or (part.startswith("{") and part.endswith("}")):
                continue
            toks = [int(x) for x in re.findall(r"\b\d{2}\b", part)]
            if toks:
                runs.append(toks)
    return runs


def load_key() -> dict[int, str]:
    kv: dict[int, str] = {}
    for raw in read_lf(HERE / "key.tsv").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or "\t" not in s:
            continue
        k, v = s.split("\t")[:2]
        if k.strip().isdigit():
            kv[int(k.strip())] = v.strip().lower()
    return kv


def load_lexicon() -> set[str]:
    return set(read_lf(HERE / "verification" / "lexicon_es_v1.txt").splitlines())


def build_bigram_logp(lex: set[str]) -> list[list[float]]:
    counts = [[1] * 26 for _ in range(26)]
    for w in lex:
        if len(w) < 3 or not w.isascii():
            continue
        for a, b in zip(w, w[1:]):
            ia, ib = ord(a) - 97, ord(b) - 97
            if 0 <= ia < 26 and 0 <= ib < 26:
                counts[ia][ib] += 1
    logp = [[0.0] * 26 for _ in range(26)]
    for i in range(26):
        tot = sum(counts[i])
        for j in range(26):
            logp[i][j] = math.log(counts[i][j] / tot)
    return logp


def band_offset_01(x: int) -> tuple[int, int]:
    if 1 <= x <= 26:
        return 0, x - 1
    if 27 <= x <= 52:
        return 1, x - 27
    if 53 <= x <= 78:
        return 2, x - 53
    return 3, (x - 79) if x >= 79 else 21


def band_offset_00(x: int) -> tuple[int, int]:
    b = min(3, x // 26)
    return b, x - 26 * b


def score_bg(text: str, bg: list[list[float]]) -> float:
    if len(text) < 2:
        return -10.0
    s = 0.0
    for a, b in zip(text, text[1:]):
        s += bg[ord(a) - 97][ord(b) - 97]
    return s / (len(text) - 1)


def exhaustive_4row_exact(
    runs: list[list[int]],
    bg: list[list[float]],
    target_shifts: tuple[int, int, int, int] | None = None,
) -> dict:
    """100% mathematically exact exhaustive search over all 26^4 = 456,976 01-indexed
    four-row tables using exact band-pair decomposition.
    Scores bigrams strictly within each run (no bigram crosses a clear-text break).
    """
    n_bg = sum(max(0, len(r) - 1) for r in runs)
    # U[b][s]: sum of within-band bigram log-probs when band b has shift s
    U = [[0.0] * 26 for _ in range(4)]
    # P[b1][b2][s1][s2]: sum of cross-band bigram log-probs for b1 < b2
    P = [[[[0.0] * 26 for _ in range(26)] for _ in range(4)] for _ in range(4)]

    for r in runs:
        bo = [band_offset_01(x) for x in r]
        for (b1, o1), (b2, o2) in zip(bo, bo[1:]):
            if b1 == b2:
                ub = U[b1]
                for s in range(26):
                    ub[s] += bg[(s + o1) % 26][(s + o2) % 26]
            elif b1 < b2:
                pmat = P[b1][b2]
                for s1 in range(26):
                    row = pmat[s1]
                    c1 = (s1 + o1) % 26
                    bg_c1 = bg[c1]
                    for s2 in range(26):
                        row[s2] += bg_c1[(s2 + o2) % 26]
            else:
                pmat = P[b2][b1]
                for s2 in range(26):
                    row = pmat[s2]
                    c2 = (s2 + o2) % 26
                    for s1 in range(26):
                        row[s1] += bg[(s1 + o1) % 26][c2]

    U0, U1, U2, U3 = U
    P01, P02, P03 = P[0][1], P[0][2], P[0][3]
    P12, P13, P23 = P[1][2], P[1][3], P[2][3]

    target_sum = None
    if target_shifts is not None:
        t0, t1, t2, t3 = target_shifts
        target_sum = (
            U0[t0] + U1[t1] + U2[t2] + U3[t3]
            + P01[t0][t1] + P02[t0][t2] + P03[t0][t3]
            + P12[t1][t2] + P13[t1][t3] + P23[t2][t3]
        )

    best_sum = -1e18
    best_sh = (0, 0, 0, 0)
    strictly_better = 0

    for s0 in range(26):
        u0 = U0[s0]
        p01_0 = P01[s0]
        p02_0 = P02[s0]
        p03_0 = P03[s0]
        for s1 in range(26):
            a01 = u0 + U1[s1] + p01_0[s1]
            p12_1 = P12[s1]
            p13_1 = P13[s1]
            # Precompute s3 contribution from s0 and s1
            c01_3 = [U3[s3] + p03_0[s3] + p13_1[s3] for s3 in range(26)]
            for s2 in range(26):
                base = a01 + U2[s2] + p02_0[s2] + p12_1[s2]
                p23_2 = P23[s2]
                # Evaluate all 26 s3 values
                if target_sum is None:
                    # Fast max only
                    best3 = -1e18
                    arg3 = 0
                    for s3 in range(26):
                        v = c01_3[s3] + p23_2[s3]
                        if v > best3:
                            best3 = v
                            arg3 = s3
                    tot = base + best3
                    if tot > best_sum:
                        best_sum = tot
                        best_sh = (s0, s1, s2, arg3)
                else:
                    thresh = target_sum - base + 1e-12
                    best3 = -1e18
                    arg3 = 0
                    for s3 in range(26):
                        v = c01_3[s3] + p23_2[s3]
                        if v > best3:
                            best3 = v
                            arg3 = s3
                        if v > thresh:
                            strictly_better += 1
                    tot = base + best3
                    if tot > best_sum:
                        best_sum = tot
                        best_sh = (s0, s1, s2, arg3)

    inv_n = 1.0 / max(1, n_bg)
    out = {
        "best_table": "".join(ALPHA[x].upper() for x in best_sh),
        "best_shifts": list(best_sh),
        "best_bg": round(best_sum * inv_n, 4),
    }
    if target_sum is not None:
        out["target_bg"] = round(target_sum * inv_n, 4)
        out["target_rank"] = strictly_better + 1
    return out


def encipher_4band(pt: str, sh: tuple[int, int, int, int], rng: random.Random) -> list[int]:
    out = []
    for ch in pt:
        idx = ord(ch) - 97
        cands = []
        for b, base in ((0, 1), (1, 27), (2, 53)):
            o = (idx - sh[b]) % 26
            cands.append(base + o)
        o3 = (idx - sh[3]) % 26
        if o3 <= 20:
            cands.append(79 + o3)
        out.append(rng.choice(cands))
    return out


def within_row_shuffle(runs: list[list[int]], rng: random.Random) -> list[list[int]]:
    """Permute tokens strictly within their own band (01-26, 27-52, 53-78, 79-99) across the telegram."""
    by_band: list[list[int]] = [[], [], [], []]
    for r in runs:
        for x in r:
            b, _ = band_offset_01(x)
            by_band[b].append(x)
    for b in range(4):
        rng.shuffle(by_band[b])
    ptrs = [0, 0, 0, 0]
    out = []
    for r in runs:
        nr = []
        for x in r:
            b, _ = band_offset_01(x)
            nr.append(by_band[b][ptrs[b]])
            ptrs[b] += 1
        out.append(nr)
    return out


def main() -> int:
    t0 = time.time()
    args = sys.argv[1:]
    full_mode = "--full" in args
    out_json = None
    if "--out-json" in args:
        idx = args.index("--out-json")
        out_json = pathlib.Path(args[idx + 1])

    runs = load_runs()
    kv = load_key()
    lex = load_lexicon()
    bg = build_bigram_logp(lex)

    r1, r2 = runs[0], runs[1]
    all_toks = r1 + r2
    lfvc_sh = (ALPHA.index("l"), ALPHA.index("f"), ALPHA.index("v"), ALPHA.index("c"))

    # Decode under 01-indexed LFVC vs 00-indexed KEUB
    pt_r1 = "".join(kv[x] for x in r1)
    pt_r2 = "".join(kv[x] for x in r2)
    keub_sh = (ALPHA.index("k"), ALPHA.index("e"), ALPHA.index("u"), ALPHA.index("b"))
    pt_r1_00 = "".join(ALPHA[(keub_sh[b] + o) % 26] for b, o in (band_offset_00(x) for x in r1))
    bg_r1_01 = score_bg(pt_r1, bg)
    bg_r1_00 = score_bg(pt_r1_00, bg)

    # 1. Exact exhaustive 26^4 = 456,976 search on R02 (Training), R01 (Holdout), and R01+R02 (Full)
    ex_r2 = exhaustive_4row_exact([r2], bg, target_shifts=lfvc_sh)
    ex_r1 = exhaustive_4row_exact([r1], bg, target_shifts=lfvc_sh)
    ex_all = exhaustive_4row_exact([r1, r2], bg, target_shifts=lfvc_sh)

    # 2. Constrained shuffled-refit controls (exact exhaustive 456,976 search on every shuffle!)
    n_shuf = 200 if full_mode else 20
    rng_full = random.Random(12345)
    full_shuf_scores = []
    for _ in range(n_shuf):
        sh = all_toks[:]
        rng_full.shuffle(sh)
        res = exhaustive_4row_exact([sh[:len(r1)], sh[len(r1):]], bg)
        full_shuf_scores.append(res["best_bg"])

    rng_row = random.Random(54321)
    row_shuf_scores = []
    for _ in range(n_shuf):
        sh_runs = within_row_shuffle([r1, r2], rng_row)
        res = exhaustive_4row_exact(sh_runs, bg)
        row_shuf_scores.append(res["best_bg"])

    target_bg = ex_all["target_bg"]
    full_ge = sum(x >= target_bg for x in full_shuf_scores)
    row_ge = sum(x >= target_bg for x in row_shuf_scores)
    z_full = (target_bg - statistics.mean(full_shuf_scores)) / max(statistics.stdev(full_shuf_scores), 1e-6)
    z_row = (target_bg - statistics.mean(row_shuf_scores)) / max(statistics.stdev(row_shuf_scores), 1e-6)

    # 3. 20 period-matched 29-token (13+16) May 1916 Spanish controls solved with exact exhaustive 456,976 search
    ctrl_rng = random.Random(19160510)
    ctrl_bgs = []
    ctrl_exact = 0
    for c1, c2 in CONTROLS_1916:
        true_sh = tuple(ctrl_rng.randrange(26) for _ in range(4))
        ct1 = encipher_4band(c1, true_sh, ctrl_rng)
        ct2 = encipher_4band(c2, true_sh, ctrl_rng)
        res = exhaustive_4row_exact([ct1, ct2], bg)
        ctrl_bgs.append(res["best_bg"])
        if tuple(res["best_shifts"]) == true_sh:
            ctrl_exact += 1

    elapsed = round(time.time() - t0, 2)

    print(f"Target: obregon1916_calles (#5774), N={len(all_toks)} (R01={len(r1)}, R02={len(r2)}), V={len(set(all_toks))}")
    print(f"01-indexed LFVC: R01='{pt_r1}' (bg={bg_r1_01:.4f}) | R02='{pt_r2}' | 00-indexed KEUB R01='{pt_r1_00}' (bg={bg_r1_00:.4f}, 52=E vs U)")
    print(f"Exhaustive 26^4 (456,976) on R02 (Training, 16): LFVC rank {ex_r2['target_rank']}/456976 (bg={ex_r2['target_bg']:.4f}; #1={ex_r2['best_table']} {ex_r2['best_bg']:.4f})")
    print(f"Exhaustive 26^4 (456,976) on R01 (Holdout, 13):  LFVC rank {ex_r1['target_rank']}/456976 (bg={ex_r1['target_bg']:.4f}; #1={ex_r1['best_table']} {ex_r1['best_bg']:.4f})")
    print(f"Exhaustive 26^4 (456,976) on R01+R02 (Full, 29): LFVC rank {ex_all['target_rank']}/456976 (bg={ex_all['target_bg']:.4f}; #1={ex_all['best_table']} {ex_all['best_bg']:.4f})")
    print(f"Full-telegram shuffled refit (n={n_shuf}, exact 26^4): mean={statistics.mean(full_shuf_scores):.4f} sd={statistics.stdev(full_shuf_scores):.4f} max={max(full_shuf_scores):.4f} z={z_full:.2f} ge={full_ge}/{n_shuf}")
    print(f"Within-row shuffled refit    (n={n_shuf}, exact 26^4): mean={statistics.mean(row_shuf_scores):.4f} sd={statistics.stdev(row_shuf_scores):.4f} max={max(row_shuf_scores):.4f} z={z_row:.2f} ge={row_ge}/{n_shuf}")
    print(f"20 period-matched 1916 Spanish controls (N=29, exact 26^4): bg mean={statistics.mean(ctrl_bgs):.4f} sd={statistics.stdev(ctrl_bgs):.4f}, exact_key_rec={ctrl_exact}/20")
    print(f"reproduce_controls: OK ({elapsed:.2f}s)")

    if out_json is not None:
        summary = {
            "target": "obregon1916_calles",
            "N": len(all_toks),
            "V": len(set(all_toks)),
            "exhaustive_r02": ex_r2,
            "exhaustive_r01": ex_r1,
            "exhaustive_full": ex_all,
            "full_shuf": {"n": n_shuf, "mean": round(statistics.mean(full_shuf_scores), 4), "sd": round(statistics.stdev(full_shuf_scores), 4), "max": round(max(full_shuf_scores), 4), "z": round(z_full, 2), "ge": full_ge},
            "row_shuf": {"n": n_shuf, "mean": round(statistics.mean(row_shuf_scores), 4), "sd": round(statistics.stdev(row_shuf_scores), 4), "max": round(max(row_shuf_scores), 4), "z": round(z_row, 2), "ge": row_ge},
            "controls_1916": {"n": 20, "mean": round(statistics.mean(ctrl_bgs), 4), "sd": round(statistics.stdev(ctrl_bgs), 4), "exact_key_rec": ctrl_exact},
            "elapsed_s": elapsed,
        }
        out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
