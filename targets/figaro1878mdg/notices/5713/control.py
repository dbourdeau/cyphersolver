#!/usr/bin/env python3
"""5,000-trial word-boundary-aware random key permutation control for figaro1878mdg (Catalogue #5713)."""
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

# Exact printed space-separated digit groups from notice_5713.jpg (no manual merging of split words)
PRINTED_GROUPS = [
    ["40", "10", "1", "60", "4"],
    ["90", "10", "5", "4", "5", "10"],
    ["1", "2", "3", "10"],
    ["60", "80", "10", "1", "4", "10"],
    ["9", "6"], ["50"], ["1", "10"],
    ["30"], ["10"],
    ["5", "10"],
    ["3", "6", "50", "2", "4", "1"],
    ["40", "8", "6", "30", "10"],
    ["9", "10", "3", "90", "10"], ["1", "10"],
    ["90", "8", "7", "3"],
    ["5", "10"],
    ["50"], ["2", "4", "1"],
    ["4", "60", "4"],
]


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def load_bounded_trigram_model() -> tuple[dict[str, float], float]:
    p = REPO / "lang" / "lexicons" / "fr.json.gz"
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        raw = json.load(fh)
    counts: dict[str, float] = collections.defaultdict(float)
    total = 0.0
    for word, freq in raw.items():
        w = _norm(word)
        if not w:
            continue
        bw = f"^{w}$"
        weight = math.log1p(freq)
        for i in range(len(bw) - 2):
            counts[bw[i : i + 3]] += weight
            total += weight
    floor = math.log(0.5 / (total + (28 ** 3) * 0.5))
    logp = {tg: math.log((c + 0.5) / (total + (28 ** 3) * 0.5)) for tg, c in counts.items()}
    return logp, floor


def load_key() -> tuple[list[str], list[str]]:
    syms, vals = [], []
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = ln.split("	")
        syms.append(parts[0].strip())
        vals.append(parts[1].strip())
    return syms, vals


def score(mapping: dict[str, str], logp: dict[str, float], floor: float) -> float:
    tot = 0.0
    n = 0
    for g in PRINTED_GROUPS:
        bw = "^" + "".join(mapping[t] for t in g) + "$"
        for i in range(len(bw) - 2):
            tot += logp.get(bw[i : i + 3], floor)
            n += 1
    return tot / n


def main() -> int:
    logp, floor = load_bounded_trigram_model()
    syms, vals = load_key()
    toks_n = sum(len(g) for g in PRINTED_GROUPS)

    real_score = score(dict(zip(syms, vals)), logp, floor)
    rng = random.Random(5713)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        sc = score(dict(zip(syms, perm)), logp, floor)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.stdev(null_scores)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    p_val = (exceed + 1) / (trials + 1)
    verdict = "pass" if (exceed == 0 and z >= 3.5) else "fail"
    print("figaro1878mdg (Catalogue #5713) — French word-boundary trigram permutation control")
    print(f"  tokens      : {toks_n}")
    print(f"  symbols     : {len(syms)}")
    print(f"  real_score  : {real_score:.4f}")
    print(f"  null_mean   : {mean:.4f} (sd={sd:.4f})")
    print(f"  z_score     : {z:.2f}")
    print(f"  exceedances : {exceed} / {trials} (p <= {p_val:.6f})")
    print(f"  verdict     : {verdict}")
    return 0 if verdict == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
