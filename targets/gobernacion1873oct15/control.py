#!/usr/bin/env python3
"""5,000-trial unsegmented random key permutation control for gobernacion1873oct15 (Catalogue #2844).

Because the 29 two-digit homophonic ciphertext groups of Clave L. 13 carry no word dividers,
this control scores the continuous 29-letter decoded stream without pre-supplying word boundaries,
combining optimal dynamic-programming Spanish lexicon segmentation log-likelihood with character
trigram log-likelihood derived from lang/lexicons/es.json.gz across 5,000 random permutations of
the 23-symbol homophonic key table.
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


def load_spanish_models() -> tuple[dict[str, float], dict[str, float], float]:
    counts3: dict[str, float] = collections.defaultdict(float)
    word_freq: dict[str, float] = {}
    tot3 = 0.0
    tot_w = 0.0
    lex_path = REPO / "lang" / "lexicons" / "es.json.gz"
    with gzip.open(lex_path, "rt", encoding="utf-8") as fh:
        raw = json.load(fh)
    for w0, freq in raw.items():
        w = _norm(w0)
        if not w:
            continue
        wt = math.log1p(freq)
        if len(w) >= 2:
            fval = float(freq)
            if fval > word_freq.get(w, 0.0):
                word_freq[w] = fval
            tot_w += fval
        for i in range(len(w) - 2):
            counts3[w[i : i + 3]] += wt
            tot3 += wt
    vocab3 = 26 ** 3
    floor3 = math.log(0.5 / (tot3 + 0.5 * vocab3))
    logp3 = {k: math.log((c + 0.5) / (tot3 + 0.5 * vocab3)) for k, c in counts3.items()}
    w_lp = {w: math.log(f / tot_w) for w, f in word_freq.items() if f >= 5.0}
    return w_lp, logp3, floor3


def load_key() -> tuple[list[str], list[str]]:
    syms, vals = [], []
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        if parts[0].strip().lower() == "code":
            continue
        syms.append(parts[0].strip())
        vals.append(parts[1].strip())
    return syms, vals


def load_tokens() -> list[str]:
    toks: list[str] = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            toks.extend(t for t in ln.split(":", 1)[1].strip().split() if t)
    return toks


def score_stream(s: str, w_lp: dict[str, float], logp3: dict[str, float], floor3: float) -> float:
    n = len(s)
    char_pen = -5.5
    dp = [-1e18] * (n + 1)
    dp[0] = 0.0
    for i in range(n):
        base = dp[i]
        if base + char_pen > dp[i + 1]:
            dp[i + 1] = base + char_pen
        max_len = min(15, n - i + 1)
        for length in range(2, max_len):
            sub = s[i : i + length]
            wsc = w_lp.get(sub)
            if wsc is not None and base + wsc > dp[i + length]:
                dp[i + length] = base + wsc
    tg = sum(logp3.get(s[i : i + 3], floor3) for i in range(n - 2))
    return dp[n] + 0.5 * tg


def main() -> int:
    w_lp, logp3, floor3 = load_spanish_models()
    syms, vals = load_key()
    toks = load_tokens()
    real_map = dict(zip(syms, vals))
    real_stream = "".join(real_map[t] for t in toks)
    real_score = score_stream(real_stream, w_lp, logp3, floor3)

    rng = random.Random(2844)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = vals[:]
        rng.shuffle(perm)
        m = dict(zip(syms, perm))
        sc = score_stream("".join(m[t] for t in toks), w_lp, logp3, floor3)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "gobernacion1873oct15",
        "catalogue": 2844,
        "metric": "unsegmented_viterbi_spanish_lexicon_plus_trigram_ll",
        "lexicons": ["es"],
        "tokens": len(toks),
        "distinct_tokens": len(syms),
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
