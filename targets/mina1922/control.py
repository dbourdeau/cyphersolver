#!/usr/bin/env python3
"""5,000-trial random key permutation control for mina1922 (Catalogue #10742).

Builds a Spanish character-trigram log-likelihood model from lang/lexicons/es.json.gz
and compares the real homophonic key against 5,000 random permutations of plaintext
letter assignments across the 31 cipher symbols (preserving homophone multiplicity).
"""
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


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def load_trigram_model() -> tuple[dict[str, float], float]:
    p = REPO / "lang" / "lexicons" / "es.json.gz"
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


def load_key() -> tuple[list[str], list[str]]:
    syms, vals = [], []
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        syms.append(parts[0].strip())
        vals.append(parts[1].strip())
    return syms, vals


def load_spans() -> list[list[str]]:
    spans = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            toks = [t for t in ln.split(":", 1)[1].strip().split("-") if t]
            spans.append(toks)
    return spans


def score(mapping: dict[str, str], spans: list[list[str]], logp: dict[str, float], floor: float) -> float:
    tot = 0.0
    n = 0
    for toks in spans:
        s = "".join(mapping[t] for t in toks)
        for i in range(len(s) - 2):
            tot += logp.get(s[i : i + 3], floor)
            n += 1
    return tot / n


def main() -> int:
    logp, floor = load_trigram_model()
    syms, vals = load_key()
    spans = load_spans()

    real_score = score(dict(zip(syms, vals)), spans, logp, floor)
    rng = random.Random(10742)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score(dict(zip(syms, perm)), spans, logp, floor)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "mina1922",
        "catalogue": 10742,
        "metric": "spanish_trigram_log_likelihood_per_trigram",
        "tokens": sum(len(sp) for sp in spans),
        "distinct_symbols": len(syms),
        "trials": trials,
        "real_score": round(real_score, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "null_max": round(mx, 4),
        "z_score": round(z, 2),
        "exceedances": exceed,
        "p_upper_bound": round((exceed + 1) / (trials + 1), 6),
        "verdict": "pass" if exceed == 0 and z >= 5.0 else "fail",
    }
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
