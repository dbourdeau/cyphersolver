#!/usr/bin/env python3
"""5,000-trial random polyphonic bucket-permutation control for figaro1888sep21 (Catalogue #5668)."""
from __future__ import annotations

import gzip
import json
import math
import pathlib
import random
import statistics
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / 'lang' / 'lexicons').is_dir())
BUCKETS = ["ak", "jtu", "isv", "hrw", "gqx", "fpy", "eoz", "dn", "cm", "bl"]
DIGIT_MAP = {str(i): i for i in range(10)}
DIGIT_MAP["g"] = 9


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(ch for ch in s if "a" <= ch <= "z")


def build_french_trie() -> tuple[list[dict[str, int]], list[float]]:
    p = REPO / "lang" / "lexicons" / "fr.json.gz"
    with gzip.open(p, "rt", encoding="utf-8") as fh:
        raw = json.load(fh)
    best_w: dict[str, float] = {}
    for word, freq in raw.items():
        if freq < 3:
            continue
        w = _norm(word)
        if 2 <= len(w) <= 12:
            wt = math.log1p(freq)
            if wt > best_w.get(w, -1.0):
                best_w[w] = wt
            if freq >= 1000 and w[0] in "aeiouh" and 3 <= len(w) <= 10:
                for cl in "jtld":
                    ew = cl + w
                    ewt = math.log1p(freq) * 0.75
                    if ewt > best_w.get(ew, -1.0):
                        best_w[ew] = ewt
    trie: list[dict[str, int]] = [{}]
    term: list[float] = [0.0]
    for w, wt in best_w.items():
        node = 0
        for ch in w:
            nxt = trie[node].get(ch)
            if nxt is None:
                nxt = len(trie)
                trie[node][ch] = nxt
                trie.append({})
                term.append(0.0)
            node = nxt
        if wt > term[node]:
            term[node] = wt
    return trie, term


def load_reversed_groups() -> list[list[int]]:
    rev_groups: list[list[int]] = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            rest = ln.split(":", 1)[1]
            for grp in rest.split(" / "):
                toks = [DIGIT_MAP[t] for t in grp.strip().split() if t]
                if toks:
                    rev_groups.append(toks[::-1])
    return rev_groups


def score_buckets(bk: list[str], rev_groups: list[list[int]], trie: list[dict[str, int]], term: list[float]) -> float:
    tot = 0.0
    for rg in rev_groups:
        length = len(rg)
        if length < 2:
            continue
        frontier = [0]
        for d in rg:
            nxt_f = []
            chars = bk[d]
            for nd in frontier:
                dmap = trie[nd]
                for c in chars:
                    ch_nd = dmap.get(c)
                    if ch_nd is not None:
                        nxt_f.append(ch_nd)
            if not nxt_f:
                frontier = []
                break
            frontier = nxt_f
        if frontier:
            best = max(term[nd] for nd in frontier)
            if best > 0.0:
                tot += length * best
    return tot


def main() -> int:
    trie, term = build_french_trie()
    rev_groups = load_reversed_groups()
    n_toks = sum(len(g) for g in rev_groups)

    real_score = score_buckets(BUCKETS, rev_groups, trie, term)
    rng = random.Random(5668)
    trials = 5000
    null_scores = []
    exceed = 0
    for _ in range(trials):
        perm = BUCKETS[:]
        rng.shuffle(perm)
        sc = score_buckets(perm, rev_groups, trie, term)
        null_scores.append(sc)
        if sc >= real_score:
            exceed += 1

    mean = statistics.mean(null_scores)
    sd = statistics.pstdev(null_scores) or 1e-9
    mx = max(null_scores)
    z = (real_score - mean) / sd
    res = {
        "target": 'figaro1888sep21',
        "catalogue": 5668,
        "metric": "reversed_polyphonic_whole_word_lexicon_log_weight",
        "lexicons": ["fr"],
        "tokens": n_toks,
        "words": len(rev_groups),
        "key_symbols": 10,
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
