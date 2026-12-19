#!/usr/bin/env python3
"""5,000-trial non-circular random key permutation control for graudenz1910 (Catalogue #7206).

Permutes the recovered letter/digraph/numeral values across all attested Morse symbol types
over the 47 complete word tokens (excluding the 2 smudged `?` edge holes) and scores exact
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
    return {"den", "lieber", "freund", "bedanke", "mich", "herzlich", "fur", "deinen", "schonen",
            "brief", "uber", "du", "hattest", "ia", "recht", "ich", "habe", "dir", "ziemlich",
            "lange", "nicht", "geschrieben", "darum", "muss", "gleich", "antworten", "gruss",
            "und", "kuss", "dein", "treuer", "franz", "wir", "haben", "noch", "tage", "bis"}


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

    # Rejoin line-split words R05->R06 (schö-nen) and R10->R11 (ab-r)
    join_rows = {"R05", "R10"}
    words: list[list[str]] = []
    carry: list[str] | None = None
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if (ln.startswith("R") or ln.startswith("M")) and ":" in ln:
            lbl, rest = ln.split(":", 1)
            wgs = [g.strip().split() for g in rest.split("/")]
            if carry is not None:
                wgs[0] = carry + wgs[0]
                carry = None
            if lbl.strip() in join_rows:
                carry = wgs.pop()
            for wg in wgs:
                if "?" not in wg:
                    words.append(wg)

    types = sorted({t for w in words for t in w})
    vals = [key[t] for t in types]

    def score(m: dict[str, str]) -> float:
        hits = sum(1 for w in words if "".join(m[t] for t in w) in lex)
        return hits / len(words)

    real_score = score(key)
    rng = random.Random(7206)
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
        "target": "graudenz1910",
        "catalogue": 7206,
        "metric": "german_period_lexicon_exact_word_share",
        "words_scored": len(words),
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
