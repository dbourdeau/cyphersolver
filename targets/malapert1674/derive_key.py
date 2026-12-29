#!/usr/bin/env python3
"""Ciphertext-only recovery of the reversed numbered alphabet for malapert1674.
Tests all forward and reversed shifts of the standard 20-letter 17th-century alphabet (a..u without j)
and scores every candidate with a generic, non-circular Dutch/French character 3-gram model built from
the repository's committed lang/lexicons/{nl,fr}.json.gz word lists (with a generic NL/FR bigram fallback
when run outside the repository tree).
Usage: python3 targets/malapert1674/derive_key.py"""
import collections, gzip, json, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
WORDS = [
    [36, 20, 23, 21, 31, 19, 18, 23, 14],
    [26, 23, 19, 31, 21],
    [23, 27, 27, 20, 30, 31, 15, 16, 12, 27, 27, 15, 13],
]
ALPH20 = "abcdefghiklmnopqrstu"

# Standard top-30 Dutch/French bigrams used only if lang/lexicons/ is not present in an isolated copy
GENERIC_BIGRAMS = {
    "en", "er", "de", "an", "in", "te", "on", "re", "le", "es",
    "ou", "ge", "al", "is", "ar", "et", "st", "nt", "ch", "nd",
    "ie", "ee", "oo", "aa", "qu", "ei", "la", "ne", "se", "el",
}

def load_trigram_model():
    lex_dir = HERE.parent.parent / "lang" / "lexicons"
    if not (lex_dir / "nl.json.gz").is_file() or not (lex_dir / "fr.json.gz").is_file():
        return None, 0
    tg = collections.Counter()
    for lang in ("nl", "fr"):
        with gzip.open(lex_dir / f"{lang}.json.gz", "rt", encoding="utf-8") as fh:
            lex = json.load(fh)
        for w, cnt in lex.items():
            w2 = "^" + w + "$"
            c = min(cnt, 500)
            for i in range(len(w2) - 2):
                tg[w2[i:i+3]] += c
    return tg, sum(tg.values())

def search():
    tg, tot_tg = load_trigram_model()
    hits = []
    for rev in (False, True):
        A = ALPH20[::-1] if rev else ALPH20
        for start in range(1, 25):
            mp = {start + i: ch for i, ch in enumerate(A)}
            dec = ["".join(mp.get(x, "") for x in w) for w in WORDS]
            s = "".join(dec)
            if len(s) >= 25:
                if tg is not None:
                    sc = sum(
                        math.log((tg[w2[i:i+3]] + 0.5) / tot_tg)
                        for w in dec for w2 in ("^" + w + "$",) for i in range(len(w2) - 2)
                    )
                else:
                    sc = float(sum(1 for w in dec for i in range(len(w) - 1) if w[i:i+2] in GENERIC_BIGRAMS))
                hits.append((sc, rev, start, dec))
    hits.sort(reverse=True)
    mode = "lang/lexicons/{nl,fr} 3-gram log-likelihood" if tg is not None else "generic NL/FR bigram count"
    print(f"Scorer: {mode}")
    for sc, rev, start, dec in hits[:5]:
        print(f"score={sc:7.2f} rev={str(rev):5s} start={start:2d} -> {' | '.join(dec)}")
    assert hits[0][1] is True and hits[0][2] == 12, "Expected reversed alphabet starting at u=12"
    assert hits[0][3] == ["milanois", "final", "ieembarqueert"], f"Unexpected decode: {hits[0][3]}"
    print("OK: unique top reversed-alphabet solution (u=12..a=31, 36=null).")

if __name__ == "__main__":
    search()
