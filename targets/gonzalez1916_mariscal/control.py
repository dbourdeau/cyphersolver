#!/usr/bin/env python3
"""Statistical null control for gonzalez1916_mariscal (cat. #13016).
Scores the mechanical decryption under the recovered key against 2,000 random
keys from the same key family using Spanish character bigram log-probabilities.
"""
from __future__ import annotations
import math, random, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Spanish character bigram frequencies (normalized log-weights from standard Spanish prose)
ES_BIGRAMS = {
    "de": 2.9, "en": 2.8, "es": 2.7, "el": 2.5, "la": 2.4, "os": 2.3, "as": 2.2,
    "ar": 2.2, "er": 2.2, "re": 2.2, "ra": 2.1, "an": 2.1, "on": 2.1, "nt": 2.0,
    "co": 2.0, "ad": 2.0, "do": 2.0, "al": 2.0, "se": 2.0, "te": 2.0, "or": 2.0,
    "ta": 1.9, "ci": 1.9, "in": 1.9, "to": 1.9, "ue": 1.9, "io": 1.9, "st": 1.8,
    "le": 1.8, "lo": 1.8, "no": 1.8, "un": 1.8, "me": 1.8, "ia": 1.8, "nd": 1.8,
    "na": 1.8, "ic": 1.7, "ro": 1.7, "ri": 1.7, "pa": 1.7, "pr": 1.7, "da": 1.7,
    "ca": 1.7, "qu": 1.7, "tr": 1.6, "ma": 1.6, "po": 1.6, "si": 1.6, "ne": 1.6,
    "su": 1.6, "cu": 1.6, "ac": 1.6, "pe": 1.6, "ti": 1.6, "mi": 1.6, "is": 1.6,
    "id": 1.5, "ec": 1.5, "di": 1.5, "so": 1.5, "at": 1.5, "it": 1.5, "il": 1.5,
    "ol": 1.5, "ul": 1.5, "ur": 1.5, "ir": 1.5, "em": 1.5, "am": 1.5, "om": 1.5,
    "im": 1.5, "ab": 1.4, "ob": 1.4, "ub": 1.4, "ba": 1.4, "be": 1.4, "bi": 1.4,
    "bo": 1.4, "ce": 1.4, "ch": 1.4, "cr": 1.4, "ef": 1.4, "eg": 1.4, "ep": 1.4,
    "et": 1.4, "ev": 1.4, "fa": 1.4, "fe": 1.4, "fi": 1.4, "fo": 1.4, "fr": 1.4,
    "fu": 1.4, "ga": 1.4, "ge": 1.4, "go": 1.4, "gr": 1.4, "gu": 1.4, "ha": 1.4,
    "he": 1.4, "hi": 1.4, "ho": 1.4, "ie": 1.4, "ig": 1.4, "li": 1.4, "ll": 1.4,
    "lu": 1.4, "mo": 1.4, "mu": 1.4, "ni": 1.4, "nu": 1.4, "oc": 1.4, "od": 1.4,
    "of": 1.4, "og": 1.4, "op": 1.4, "ot": 1.4, "pl": 1.4, "pu": 1.4, "rr": 1.4,
    "ru": 1.4, "sa": 1.4, "ua": 1.4, "ud": 1.4, "ui": 1.4, "um": 1.4, "us": 1.4,
    "va": 1.4, "ve": 1.4, "vi": 1.4, "vo": 1.4, "ya": 1.4, "ye": 1.4, "za": 1.4,
}
VOWELS = set("aeiou")

def score_text(s: str) -> float:
    if len(s) < 2:
        return 0.0
    bg = sum(ES_BIGRAMS.get(s[i:i+2], -0.8) for i in range(len(s) - 1)) / (len(s) - 1)
    vr = sum(1 for c in s if c in VOWELS) / len(s)
    # Spanish vowel ratio is ~0.45
    return bg - 2.0 * abs(vr - 0.45)

def load_key() -> dict[str, str]:
    kv = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("code\t") or ln.startswith("cipher\t"):
            continue
        parts = ln.split("\t")
        if len(parts) >= 2:
            kv[parts[0].strip()] = parts[1].strip().lower()
    return kv

def load_runs() -> list[list[str]]:
    runs = []
    cur = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        for part in re.split(r"(\{[^}]*\})", s):
            part = part.strip()
            if not part:
                continue
            if part.startswith("{") and part.endswith("}"):
                if cur:
                    runs.append(cur)
                    cur = []
            else:
                toks = re.findall(r"\b\d{2}\b", part)
                if toks:
                    cur.extend(toks)
    if cur:
        runs.append(cur)
    return runs

def main() -> int:
    key = load_key()
    runs = load_runs()
    real_score = sum(score_text("".join(key.get(t, "?") for t in r)) * len(r) for r in runs) / sum(len(r) for r in runs)

    rng = random.Random(13016)
    keys_list = list(key.keys())
    vals_list = list(key.values())
    n_trials = 2000
    null_scores = []
    for _ in range(n_trials):
        shuf = vals_list[:]
        rng.shuffle(shuf)
        rk = dict(zip(keys_list, shuf))
        sc = sum(score_text("".join(rk.get(t, "?") for t in r)) * len(r) for r in runs) / sum(len(r) for r in runs)
        null_scores.append(sc)

    mean = sum(null_scores) / n_trials
    std = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / n_trials)
    z = (real_score - mean) / std if std > 0 else 0.0
    ge = sum(1 for x in null_scores if x >= real_score)
    best_null = max(null_scores)
    print(f"Control for gonzalez1916_mariscal (cat. #13016):")
    print(f"  Tokens: {sum(len(r) for r in runs)} across {len(runs)} run(s)")
    print(f"  Real key score: {real_score:.4f}")
    print(f"  Null mean +/- std (n={n_trials}): {mean:.4f} +/- {std:.4f} (best={best_null:.4f})")
    print(f"  Z-score: {z:.2f}, p <= {(ge + 1) / (n_trials + 1):.6f} ({ge}/{n_trials} >= real)")
    if z < 3.0 or ge > 0:
        print("FAIL: insufficient separation from null", file=sys.stderr)
        return 1
    print("PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
