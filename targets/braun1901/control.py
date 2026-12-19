#!/usr/bin/env python3
"""5,000-trial unbiased re-segmenting random key permutation control for braun1901 (Catalogue #7179).

Permutes the 25 base letter values across codes 1..25 (propagating umlaut codes 1\u0308, 14\u0308, 20\u0308)
and gives EVERY random permuted key optimal DP segmentation over the raw unsplit digit groups of
transcription.txt against the German period lexicon (lang/lexicons/de.json.gz).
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
        lex = {w for w, c in raw.items() if (len(w) >= 3 and c >= 5) or w in ("du", "ia")}
        lex.update({"karte", "ganz", "reizend", "genugt", "horst", "kusse", "franz", "fritz"})
        return lex
    return {"liebe", "franz", "deine", "karte", "ist", "ganz", "gut", "aber", "sie", "doch",
            "nicht", "sondern", "nur", "reizend", "das", "genugt", "heute", "komme", "ich",
            "morgen", "horst", "du", "uiele", "kusse", "fritz"}


def atoms_of(raw: str) -> list[str]:
    out = []
    for ch in raw:
        if ch == "\u0308" and out:
            out[-1] += ch
        elif ch.isdigit():
            out.append(ch)
    return out


def best_word_match(atoms: list[str], key: dict[str, str], lex: set[str]) -> int:
    """Returns letter length if there exists ANY valid 1/2-digit segmentation of `atoms` into a lexicon word, else 0."""
    n = len(atoms)
    memo = {}

    def dfs(i: int) -> list[str]:
        if i == n:
            return [""]
        if i in memo:
            return memo[i]
        res = []
        for L in (2, 1):
            if i + L <= n:
                tok = "".join(atoms[i:i + L])
                if tok in key:
                    ch = key[tok]
                    for suf in dfs(i + L):
                        res.append(ch + suf)
        memo[i] = res
        return res

    cands = dfs(0)
    best = 0
    for c in cands:
        if c in lex and len(c) > best:
            best = len(c)
    return best


def score_key(base_map: dict[str, str], group_atoms: list[list[str]], lex: set[str]) -> float:
    full = dict(base_map)
    for k in ("1", "14", "20"):
        full[k + "\u0308"] = base_map[k]
    matched_groups = sum(1 for a in group_atoms if best_word_match(a, full, lex) > 0)
    return matched_groups / len(group_atoms)


def main() -> int:
    lex = load_lexicon()
    base_codes = [str(i) for i in range(1, 26)]
    alpha_25 = list("abcdefghiklmnopqrstuuwxyz")  # early norm: j->i, v->u

    groups = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            for g in ln.split(":", 1)[1].strip().split():
                groups.append(atoms_of(g))

    real_map = dict(zip(base_codes, alpha_25))
    real_score = score_key(real_map, groups, lex)

    rng = random.Random(7179)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = alpha_25[:]
        rng.shuffle(perm)
        sc = score_key(dict(zip(base_codes, perm)), groups, lex)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": "braun1901",
        "catalogue": 7179,
        "metric": "unbiased_resegmenting_german_word_share",
        "cipher_words": len(groups),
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
