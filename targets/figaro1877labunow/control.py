#!/usr/bin/env python3
"""5,000-trial random key permutation control for figaro1877labunow (Catalogue #5624).

Permutes the plaintext letter assignments across all 21 attested cipher letters in key.tsv
and scores the decoded Polish words under a Polish character-trigram log-likelihood model
built from lang/lexicons/pl.json.gz.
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
    s = s.replace("ł", "l").replace("Ł", "L")
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def load_trigram_model() -> tuple[dict[str, float], float]:
    p = REPO / "lang" / "lexicons" / "pl.json.gz"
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


def load_words() -> list[list[str]]:
    words = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            rest = ln.split(":", 1)[1].strip()
            for w in rest.split("  "):
                toks = [t for t in w.strip().split() if t]
                if toks:
                    words.append(toks)
    return words


def score(mapping: dict[str, str], words: list[list[str]], logp: dict[str, float], floor: float) -> float:
    s = "".join("".join(mapping[t] for t in w) for w in words)
    tot = 0.0
    n = 0
    for i in range(len(s) - 2):
        tot += logp.get(s[i : i + 3], floor)
        n += 1
    return tot / n


def main() -> int:
    logp, floor = load_trigram_model()
    syms, vals = load_key()
    words = load_words()
    n_toks = sum(len(w) for w in words)

    real_score = score(dict(zip(syms, vals)), words, logp, floor)
    rng = random.Random(5624)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score(dict(zip(syms, perm)), words, logp, floor)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "figaro1877labunow",
        "catalogue": 5624,
        "metric": "polish_trigram_log_likelihood_per_trigram",
        "tokens": n_toks,
        "distinct_symbols": len(syms),
        "trials": trials,
        "real_score": round(real_score, 4),
        "null_mean": round(mean, 4),
        "null_sd": round(sd, 4),
        "null_max": round(mx, 4),
        "z_score": round(z, 2),
        "exceedances": exceed,
        "p_upper_bound": round((exceed + 1) / (trials + 1), 6),
        "verdict": "pass" if exceed == 0 and z >= 4.0 else "fail",
    }
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
