#!/usr/bin/env python3
"""measure_grille_holdout.py - Pre-registered zero-shot holdout measurement for a 20x20
3-pass Cardan grille transposition, compatible with Cyphersolver tools/holdout/check.py.

Scores frozen grille_4980_v1.json on unseen holdout_4938_v1.tsv against 9,999 seeded
random no-adjacent P=3 grilles on BOTH pl-1790 order-5 LM (spaces=False) AND 'early'-normalized
Polish lexicon coverage (lexicon_v1.txt). Writes RESULT_v1.json once (refuses if it exists)."""

from __future__ import annotations

import collections
import datetime
import hashlib
import json
import os
import platform
import random
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Locate repo root (scratch_repo_mirror or cyphersolver) containing tools/holdout and lang/
ROOT = HERE
for _ in range(5):
    if (ROOT / "tools" / "holdout" / "freeze.py").is_file():
        break
    ROOT = ROOT.parent

sys.path.insert(0, str(ROOT / "tools" / "holdout"))
sys.path.insert(0, str(ROOT))
import freeze    # noqa: E402
import gitstate  # noqa: E402
from lang import lm  # noqa: E402

TOOL = "cyphersolver-holdout-grille/1"
BOS = "niez"


def load_holdout_grid(path: Path) -> list[list[list[str]]]:
    pages: dict[str, dict[int, list[str]]] = collections.defaultdict(dict)
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip() or ln.startswith("#"):
            continue
        p = ln.split("\t")
        pages[p[0]][int(p[1])] = [c.strip() for c in p[2:22]]
    out = []
    for pname in sorted(pages):
        rmap = pages[pname]
        out.append([rmap[r] for r in sorted(rmap)])
    return out


def score_grille_o5(blocks_m: list[list[list[str]]], g: list[list[int]], m5, P: int = 3) -> float:
    lp = 0.0
    nch = 0
    for pid in range(P):
        for blk in blocks_m:
            R = min(len(blk), len(g))
            s = BOS + "".join(blk[r][c] for r in range(R) for c in range(20) if g[r][c] == pid and blk[r][c])
            idx = m5.encode(s)
            if len(idx) > 4:
                lp += float(m5.score_idx(idx))
                nch += len(idx) - 4
    return lp / max(1, nch)


def lex_cov_early(text: str, lex: set[str]) -> float:
    n = len(text)
    if n == 0:
        return 0.0
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        best[i] = best[i - 1]
        for L in range(4, min(16, i) + 1):
            if text[i - L : i] in lex and best[i - L] + L > best[i]:
                best[i] = best[i - L] + L
    return best[n] / n


def score_grille_lex(blocks_e: list[list[list[str]]], g: list[list[int]], lex: set[str], P: int = 3) -> float:
    covs = []
    for pid in range(P):
        for blk in blocks_e:
            R = min(len(blk), len(g))
            s = "".join(blk[r][c] for r in range(R) for c in range(20) if g[r][c] == pid and blk[r][c])
            if s:
                covs.append(lex_cov_early(s, lex))
    return sum(covs) / max(1, len(covs))


def random_noadj_grid(rng: random.Random, P: int = 3) -> list[list[int]]:
    g = []
    for _ in range(20):
        row = [rng.randrange(P)]
        for _ in range(19):
            row.append(rng.choice([x for x in range(P) if x != row[-1]]))
        g.append(row)
    return g


def main(argv: list[str]) -> int:
    if not argv:
        sys.exit("Usage: measure_grille_holdout.py PROTOCOL_v1.json")
    proto_path = Path(argv[0]).resolve()
    base = proto_path.parent
    P_cfg = json.loads(proto_path.read_text(encoding="utf-8"))
    res_path = base / P_cfg["result"]
    if res_path.exists():
        sys.exit(f"Refusing: result file {res_path} already exists (passage is burnt).")

    manifest_path = base / P_cfg["manifest"]
    if not freeze.verify(str(manifest_path), quiet=True):
        sys.exit("Refusing: manifest verification failed.")

    m_sha = freeze.sha256(str(manifest_path))
    mc = gitstate.adding_commit(str(ROOT), str(manifest_path))
    if not mc:
        sys.exit("Refusing: manifest is not committed in git.")

    tsr_meta = None
    ts_cfg = P_cfg.get("timestamp") or {}
    if "rfc3161" in ts_cfg:
        tpath = base / ts_cfg["rfc3161"]
        info = gitstate.tsr_info(str(tpath))
        if info is None:
            sys.exit(f"Refusing: cannot read RFC 3161 reply {tpath} (check openssl on PATH).")
        tsr_meta = {"file": ts_cfg["rfc3161"], "imprint": info[0], "time": info[1]}

    grille_obj = json.loads((base / P_cfg["grille"]).read_text(encoding="utf-8"))
    g_key = grille_obj["grid"]
    P_passes = int(grille_obj["P"])

    blocks_raw = load_holdout_grid(base / P_cfg["holdout"])
    blocks_m = [[[lm.norm(c, "modern", spaces=False) if c != "_" else "" for c in row] for row in blk] for blk in blocks_raw]
    blocks_e = [[[lm.norm(c, "early", spaces=False) if c != "_" else "" for c in row] for row in blk] for blk in blocks_raw]

    lex = {ln.strip() for ln in (base / P_cfg["lexicon"]).read_text(encoding="utf-8").splitlines() if ln.strip()}
    m5 = lm.load("pl-1790", order=5, spaces=False)

    real_o5 = score_grille_o5(blocks_m, g_key, m5, P_passes)
    real_lex = score_grille_lex(blocks_e, g_key, lex, P_passes)

    n_ctrl = int(P_cfg["controls"])
    rng = random.Random(int(P_cfg["seed"]))
    ctrl_o5 = [score_grille_o5(blocks_m, random_noadj_grid(rng, P_passes), m5, P_passes) for _ in range(n_ctrl)]

    c_mean = statistics.mean(ctrl_o5)
    c_sd = statistics.stdev(ctrl_o5)
    c_best = max(ctrl_o5)
    n_ge = sum(1 for x in ctrl_o5 if x >= real_o5)
    z = (real_o5 - c_mean) / max(1e-9, c_sd)
    p_val = (n_ge + 1) / (n_ctrl + 1)

    thresh = float(P_cfg["threshold"])
    margin = float(P_cfg["margin"])
    passed = (real_o5 >= thresh) and (real_o5 >= c_best + margin)
    verdict = "VALIDATED" if passed else "NOT VALIDATED"

    result = {
        "tool": TOOL,
        "name": P_cfg["name"],
        "measured_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dry_run": False,
        "manifest": P_cfg["manifest"],
        "manifest_sha256": m_sha,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest(),
        "python": platform.python_version(),
        "git": {
            "manifest_commit": mc,
            "manifest_commit_on_remote": False,
            "rfc3161": tsr_meta,
        },
        "metric": P_cfg["metric"],
        "score_o5": round(real_o5, 5),
        "score_lex_early": round(real_lex, 5),
        "threshold_o5": thresh,
        "margin_o5": margin,
        "controls": {
            "n": n_ctrl,
            "seed": int(P_cfg["seed"]),
            "mean": round(c_mean, 5),
            "sd": round(c_sd, 5),
            "best": round(c_best, 5),
            "n_ge_score": n_ge,
            "z": round(z, 2),
            "p": round(p_val, 5),
        },
        "verdict": verdict,
    }
    res_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[{verdict}] o5={real_o5:.4f} (best_ctrl={c_best:.4f}, mean={c_mean:.4f}, z={z:+.2f}, p={p_val:.5f}) | lex_early={real_lex:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
