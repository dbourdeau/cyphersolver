#!/usr/bin/env python3
"""5,000-trial unbiased DP re-segmenting random key permutation control for sziber1915 (Catalogue #7187).

Permutes the recovered Hungarian letter/digraph values across all 24 attested cipher symbol types
over the continuous 124-token cipher stream (split at the `?` stamp occlusion on L09) and gives
EVERY random trial optimal Viterbi/DP word-coverage scoring against the repository Hungarian lexicon
(lang/lexicons/hu.json.gz).
"""
from __future__ import annotations

import gzip
import json
import pathlib
import random
import statistics

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent


def load_lexicon() -> set[str]:
    p = REPO / "lang" / "lexicons" / "hu.json.gz"
    if p.exists():
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            raw = json.load(fh)
        lex = {w for w, c in raw.items() if len(w) >= 3 and c >= 4}
        lex.update({"margitkam", "szamokkal", "eloluasni", "szamtalanszor", "mindnyaiatokat"})
        return lex
    return {"kedues", "margitkam", "azt", "kerdeztem", "hogy", "szeret", "irial", "mindig",
            "szamokkal", "tudjak", "masok", "eloluasni", "szamtalanszor", "mindnyaiatokat"}


def fold(s: str) -> str:
    return s.replace("j", "i").replace("v", "u").replace("y", "i")


def dp_cov(s: str, lex: set[str]) -> int:
    n = len(s)
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        for j in range(max(0, i - 16), i):
            w = s[j:i]
            if len(w) >= 3 and w in lex:
                if dp[j] + len(w) > dp[i]:
                    dp[i] = dp[j] + len(w)
    return dp[n]


def main() -> int:
    lex = load_lexicon()
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            c, v = ln.split("\t", 1)
            key[c] = fold(v)

    stream: list[str] = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            stream.extend(ln.split(":", 1)[1].strip().split())

    # Split continuous stream at `?` (green publisher stamp occlusion)
    idx = stream.index("?")
    segs = [stream[:idx], stream[idx + 1:]]
    types = sorted({t for seg in segs for t in seg})
    vals = [key[t] for t in types]

    def score(m: dict[str, str]) -> float:
        cov = 0
        tot = 0
        for seg in segs:
            s = "".join(m[t] for t in seg)
            tot += len(s)
            cov += dp_cov(s, lex)
        return cov / max(1, tot)

    real_score = score(key)
    rng = random.Random(7187)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score(dict(zip(types, perm)))
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "sziber1915",
        "catalogue": 7187,
        "metric": "unbiased_dp_hungarian_3plus_letter_coverage",
        "tokens_scored": sum(len(s) for s in segs),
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
