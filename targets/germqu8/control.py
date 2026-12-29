#!/usr/bin/env python3
"""Exact permutation control over all 5! = 120 vowel assignments for Frankfurt Ms. germ. qu. 8."""
import itertools, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent

LATIN_LEX = {
    "recipe", "magnam", "de", "ferro", "pro", "nitri", "uiride", "eris", "lune",
    "sulfuris", "cinobrio", "sale", "quomodo", "fiat", "uerum", "aurum", "conbusti",
    "salis", "armoniaci", "calcem", "pestilenciam", "laminam", "fixacione", "uitrioli",
    "preparacio", "communis", "faciliter", "calce", "solis", "preseruatiuum",
    "remedium", "aqua", "martis", "acetum", "ignis", "terra", "oleum", "argentum",
    "plumbum", "stannum", "cuprum", "mercurius", "sulfur", "sal", "calx", "uino",
    "alumen", "tartarum", "uena", "ueni", "uide", "dare", "dare", "fere", "mare",
    "male", "mola", "solo", "sola", "salo", "sula", "sile", "sila", "selo", "sela",
    "lima", "luma", "lama", "lana", "luna", "line", "lene", "lane", "furo", "fero",
    "faro", "foro", "fora", "fara", "fura", "fere", "rape", "rupe", "rope", "ripe",
    "pre", "pra", "pri", "pru", "da", "di", "do", "du", "eras", "eros", "arus", "iris",
    "oris", "uris", "aras", "ares", "aris", "aros", "arus", "oras", "ores", "oros",
}

def decode_tok(tok, key):
    out = []
    i = 0
    while i < len(tok):
        if tok[i] == "(":
            j = tok.index(")", i)
            out.append(tok[i + 1 : j])
            i = j + 1
        else:
            ch = tok[i]
            out.append(key[ch] if ch in key else ch)
            i += 1
    return "".join(out)

def main():
    words = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s and not s.startswith("#") and not s.startswith("@ "):
            words.append(s.split())
    real_key = {"1": "a", "2": "e", "3": "i", "4": "o", "5": "u"}
    def score(k):
        return sum(1 for w in words if "".join(decode_tok(t, k) for t in w) in LATIN_LEX)
    real = score(real_key)
    scores = []
    ge = 0
    for perm in itertools.permutations(["a", "e", "i", "o", "u"]):
        k = dict(zip(["1", "2", "3", "4", "5"], perm))
        sc = score(k)
        scores.append(sc)
        if sc >= real:
            ge += 1
    mean = sum(scores) / len(scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in scores) / len(scores))
    z = (real - mean) / sd if sd else 0.0
    print(f"real={real}/{len(words)} perm_mean={mean:.2f} perm_sd={sd:.2f} z={z:.2f} rank_ties={ge}/{len(scores)}")

if __name__ == "__main__":
    main()
