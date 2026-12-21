#!/usr/bin/env python3
"""5,000-trial random 25-letter alphabet permutation control for figaro1883jul20 (Catalogue #5799)."""
from __future__ import annotations

import collections
import gzip
import json
import math
import pathlib
import random
import statistics
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
ALPHA25 = "abcdefghijklmnopqrstuvxyz"


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def load_trigram_model() -> tuple[dict[str, float], float]:
    p = REPO / "lang" / "lexicons" / "fr.json.gz"
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        raw = json.load(fh)
    counts: dict[str, float] = collections.defaultdict(float)
    total = 0.0
    for word, freq in raw.items():
        w = _norm(word)
        if len(w) < 3:
            continue
        weight = math.log1p(freq)
        for i in range(len(w) - 2):
            tg = w[i : i + 3]
            counts[tg] += weight
            total += weight
    floor = math.log(0.5 / (total + 17576 * 0.5))
    logp = {tg: math.log((c + 0.5) / (total + 17576 * 0.5)) for tg, c in counts.items()}
    return logp, floor


def load_tokens() -> list[tuple[int, str]]:
    toks = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            for t in ln.split(":", 1)[1].strip().split():
                sh, ch = t.split(":")
                toks.append((int(sh), ch))
    return toks


def score_alphabet(alpha: str, toks: list[tuple[int, str]], logp: dict[str, float], floor: float) -> float:
    inv = {c: i for i, c in enumerate(alpha)}
    s = "".join(alpha[(inv[ch] - sh) % 25] for sh, ch in toks)
    tot = 0.0
    n = 0
    for i in range(len(s) - 2):
        tot += logp.get(s[i : i + 3], floor)
        n += 1
    return tot / n


def main() -> int:
    logp, floor = load_trigram_model()
    toks = load_tokens()
    real_score = score_alphabet(ALPHA25, toks, logp, floor)

    rng = random.Random(5799)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = list(ALPHA25)
        rng.shuffle(perm)
        sc = score_alphabet("".join(perm), toks, logp, floor)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "figaro1883jul20",
        "catalogue": 5799,
        "metric": "french_trigram_log_likelihood_per_trigram",
        "tokens": len(toks),
        "distinct_symbols": len({c for _, c in toks}),
        "trials": trials,
        "real_score": round(real_score, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "null_max": round(mx, 4),
        "z_score": round(z, 2),
        "exceedances": exceed,
        "p_upper_bound": round((exceed + 1) / (trials + 1), 6),
        "verdict": "pass" if exceed == 0 and z >= 3.5 else "fail",
    }
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
