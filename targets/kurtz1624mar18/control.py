#!/usr/bin/env python3
"""5,000-trial random key permutation control for kurtz1624mar18 (Catalogue #5465).

Permutes the plaintext letter assignments across all letter-cipher symbols in key.tsv
(preserving homophone multiplicity and propagating umlaut marks) and scores decoded words
against the German period lexicon (lang/lexicons/de.json.gz).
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
    p = REPO / "lang" / "lexicons" / "de.json.gz"
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        raw = json.load(fh)
    # Use standard German lexicon entries (fold umlauts and v/u, j/y/i)
    lex = set()
    for w, c in raw.items():
        if len(w) >= 2 and c >= 3:
            lex.add(_fold(w.lower()))
    return lex


def _fold(s: str) -> str:
    return (
        s.replace("ä", "a")
        .replace("ö", "o")
        .replace("ü", "u")
        .replace("ß", "ss")
        .replace("j", "i")
        .replace("y", "i")
        .replace("v", "u")
    )


def load_key() -> dict[str, str]:
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        parts = ln.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def load_words() -> list[list[str]]:
    words = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            for w in ln.split(":", 1)[1].strip().split():
                toks = [t for t in w.split("-") if t]
                if toks and toks != ["EMA"]:
                    words.append(toks)
    return words


def score_key(mapping: dict[str, str], words: list[list[str]], lex: set[str]) -> float:
    hits = 0
    for toks in words:
        dec = _fold("".join(mapping.get(t, "?") for t in toks).lower())
        if dec in lex:
            hits += 1
    return hits / len(words)


def main() -> int:
    lex = load_lexicon()
    key = load_key()
    words = load_words()

    # Separate base letter symbols from umlaut variants and nomenclator
    umlaut_parents = {"a\u0308": "a", "O\u0308": "O", "t\u0308": "t"}
    base_syms = [k for k in key if k != "EMA" and k not in umlaut_parents]
    base_vals = [key[k] for k in base_syms]

    def expand(bmap: dict[str, str]) -> dict[str, str]:
        full = dict(bmap)
        for u, par in umlaut_parents.items():
            full[u] = bmap[par]
        full["EMA"] = "e.May."
        return full

    real_score = score_key(expand(dict(zip(base_syms, base_vals))), words, lex)

    rng = random.Random(5465)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = base_vals[:]
        rng.shuffle(perm)
        sc = score_key(expand(dict(zip(base_syms, perm))), words, lex)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "kurtz1624mar18",
        "catalogue": 5465,
        "metric": "german_lexicon_word_match_rate",
        "cipher_words": len(words),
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
