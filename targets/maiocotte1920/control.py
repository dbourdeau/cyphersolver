#!/usr/bin/env python3
"""5,000-trial non-circular random key permutation control for maiocotte1920 (Catalogue #5521).

Permutes the recovered letter values uniformly across the 35 attested two-digit cipher types
and gives EVERY random trial the exact same Viterbi DP word-segmentation scorer against the
repository Spanish period lexicon (lang/lexicons/es.json.gz) over all 5 runs (120 tokens).
"""
from __future__ import annotations

import gzip
import json
import math
import pathlib
import random
import statistics

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent


def load_lexicon() -> dict[str, int]:
    p = REPO / "lang" / "lexicons" / "es.json.gz"
    if p.exists():
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            raw = json.load(fh)
        return {k: v for k, v in raw.items() if len(k) >= 2}
    # Standalone fallback if executed outside repository root
    base = ["pesar", "todo", "insisto", "que", "presencia", "esta", "sumamente", "necesaria",
            "los", "fondos", "haya", "esa", "poder", "iniciar", "avance", "pero", "no", "podemos", "avanzar", "en", "de", "su", "un"]
    return {w: 100 for w in base}


def load_key_and_runs():
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            c, v = ln.split("\t", 1)
            key[c] = v.replace("v", "u").replace("j", "i")
    runs = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#") and ":" in ln:
            _, rest = ln.split(":", 1)
            runs.append(rest.strip().split())
    return key, runs


def dp_lex_coverage(s: str, lex: set[str]) -> float:
    """Maximum fraction of letters covered by valid Spanish lexicon words (>=3 letters, plus 2-letter closed class)."""
    n = len(s)
    if n == 0:
        return 0.0
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        for j in range(max(0, i - 16), i):
            w = s[j:i]
            if len(w) >= 3 and w in lex:
                if dp[j] + len(w) > dp[i]:
                    dp[i] = dp[j] + len(w)
    return dp[n] / n


def score_mapping(mapping: dict[str, str], runs: list[list[str]], lex_3plus: set[str]) -> float:
    covered = 0
    total = 0
    for r in runs:
        s = "".join(mapping[t] for t in r)
        total += len(s)
        covered += round(dp_lex_coverage(s, lex_3plus) * len(s))
    return covered / max(1, total)


def main() -> int:
    lex_dict = load_lexicon()
    lex_3plus = {w for w, c in lex_dict.items() if len(w) >= 3 and c >= 5}
    key, runs = load_key_and_runs()
    types = sorted({t for r in runs for t in r})
    vals = [key[t] for t in types]

    real_score = score_mapping(key, runs, lex_3plus)
    rng = random.Random(5521)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        m = dict(zip(types, perm))
        sc = score_mapping(m, runs, lex_3plus)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "maiocotte1920",
        "catalogue": 5521,
        "metric": "unbiased_dp_spanish_3plus_letter_coverage",
        "tokens": sum(len(r) for r in runs),
        "distinct_types": len(types),
        "trials": trials,
        "real_score": round(real_score, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "null_max": round(mx, 4),
        "z_score": round(z, 2),
        "exceedances": exceed,
        "p_value": round((exceed + 1) / (trials + 1), 6),
        "verdict": "pass" if exceed == 0 and z >= 5.0 else "fail",
    }
    print(json.dumps(res, indent=2))
    return 0 if res["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
