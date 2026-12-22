#!/usr/bin/env python3
"""5,000-trial random key permutation control for figaro1879aug08 (Catalogue #5845)."""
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
REPO = HERE.parents[3]  # repository root, from targets/<target>/notices/<n>/
LANGS = ['fr']
FIXED_PLAIN = set([])


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def load_prefix_trigram_model() -> tuple[dict[str, float], float]:
    counts: dict[str, float] = collections.defaultdict(float)
    total = 0.0
    for lg in LANGS:
        p = REPO / "lang" / "lexicons" / f"{lg}.json.gz"
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            raw = json.load(fh)
        for word, freq in raw.items():
            w = _norm(word)
            if len(w) < 2:
                continue
            weight = math.log1p(freq)
            pw = f"^{w}"
            for i in range(len(pw) - 2):
                counts[pw[i : i + 3]] += weight
                total += weight
    vocab_3 = 27 * 26 * 26
    floor = math.log(0.5 / (total + vocab_3 * 0.5))
    logp = {tg: math.log((c + 0.5) / (total + vocab_3 * 0.5)) for tg, c in counts.items()}
    return logp, floor


def load_key() -> tuple[list[str], list[str], dict[str, str]]:
    syms, vals = [], []
    fixed_map: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        k, v = parts[0].strip(), parts[1].strip()
        if v == "?":
            fixed_map[k] = ""
        elif k in FIXED_PLAIN:
            fixed_map[k] = v
        else:
            syms.append(k)
            vals.append(v)
    return syms, vals, fixed_map


def load_words() -> list[list[str]]:
    words: list[list[str]] = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            rest = ln.split(":", 1)[1]
            for grp in rest.split("/"):
                toks = [t for t in grp.strip().split() if t]
                if toks:
                    words.append(toks)
    return words


def score(mapping: dict[str, str], words: list[list[str]], logp: dict[str, float], floor: float) -> float:
    tot = 0.0
    n = 0
    for w in words:
        pw = "^" + "".join(mapping.get(t, "") for t in w)
        if len(pw) >= 3:
            for i in range(len(pw) - 2):
                tot += logp.get(pw[i : i + 3], floor)
                n += 1
    return tot / max(n, 1)


def main() -> int:
    logp, floor = load_prefix_trigram_model()
    syms, vals, fixed_map = load_key()
    words = load_words()
    n_toks = sum(len(w) for w in words)

    real_map = dict(fixed_map)
    real_map.update(zip(syms, vals))
    real_score = score(real_map, words, logp, floor)

    rng = random.Random(5845)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        mp = dict(fixed_map)
        mp.update(zip(syms, perm))
        sc = score(mp, words, logp, floor)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": 'figaro1879aug08',
        "catalogue": 5845,
        "metric": "word_prefix_trigram_log_likelihood",
        "lexicons": LANGS,
        "tokens": n_toks,
        "words": len(words),
        "key_symbols": len(syms),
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
