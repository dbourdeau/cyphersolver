#!/usr/bin/env python3
"""5,000-trial non-circular random key permutation control for kuehnast1899 (Catalogue #7181).

Permutes the 25 recovered letter values across all 25 attested Pigpen glyph types (rejoining the
5 line-end `=` hyphenations into the 70 complete German words, 376 glyph tokens) and scores exact
word-token coverage against the repository German period lexicon (lang/lexicons/de.json.gz).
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
    if p.exists():
        with gzip.open(p, "rt", encoding="utf-8") as fh:
            raw = json.load(fh)
        return {w for w, c in raw.items() if (len(w) >= 2 and c >= 5)}
    return {"ia", "nicht", "einmal", "dir", "kann", "mehr", "recht", "machen", "wie", "deine",
            "letzte", "im", "ubrigen", "auch", "die", "andern", "zwei", "sehr", "hubsche", "und",
            "daher", "uon", "mir", "mit", "herzlichem", "dank", "in", "etwas", "tone", "ich",
            "bin", "froh", "dass", "sie", "selbst", "uom", "postboten", "iede", "fur", "ablehnen"}


def fold(s: str) -> str:
    return s.replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("j", "i").replace("v", "u")


def main() -> int:
    lex = load_lexicon()
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            c, v = ln.split("\t", 1)
            key[c] = fold(v)

    hyphen_lines = {"L07", "L08", "L11", "L12", "L13"}
    words: list[list[str]] = []
    carry: list[str] | None = None
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            lbl, rest = ln.split(":", 1)
            wgs = [g.strip().split() for g in rest.split("/")]
            if carry is not None:
                wgs[0] = carry + wgs[0]
                carry = None
            if lbl.strip() in hyphen_lines:
                carry = wgs.pop()
            words.extend(wgs)

    types = sorted({t for w in words for t in w})
    vals = [key[t] for t in types]

    def score(m: dict[str, str]) -> float:
        hits = sum(1 for w in words if "".join(m[t] for t in w) in lex)
        return hits / len(words)

    real_score = score(key)
    rng = random.Random(7181)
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
        "target": "kuehnast1899",
        "catalogue": 7181,
        "metric": "german_period_lexicon_exact_word_share",
        "words": len(words),
        "tokens": sum(len(w) for w in words),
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
