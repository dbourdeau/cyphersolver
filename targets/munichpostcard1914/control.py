"""Could so many listed values turn any text into German words?

    python targets/munichpostcard1914/control.py

Counts the fully valued cipher groups of four or more signs that have at least one spelling in the repository's German word list,
over all listed values. Then repeats the count with the value sets dealt out at random among the same signs: vowels
among the vowel signs, consonant sets among the consonant signs, y fixed. 2,000 random keys, fixed seed.
"""
import gzip
import json
import random

import replay

VOWELS = "x:+-*BUO"
words = [w for _, (w,) in replay.mechanical() if len(w) >= 4 and all(v for _, v in w)]
fold = str.maketrans({"ä": "a", "ö": "o", "ü": "u", "v": "u", "j": "i"})
with gzip.open(replay.HERE.parents[1] / "lang" / "lexicons" / "de.json.gz", "rt", encoding="utf-8") as f:
    LIST = {w for w in json.load(f) if len(w) >= 4}
PREFIX = {w[:i] for w in LIST for i in range(len(w) + 1)}
key = {s: {c.translate(fold) for c in [v, *replay.POLYPHONY.get(s, [])]}
       for s, v in replay.values.items() if v and s != "y"}


def hit(word, table):
    found = {""}
    for sign, _ in word:
        found = {p + c for p in found for c in table.get(sign, "y")} & PREFIX
        if not found:
            return False
    return bool(found & LIST)


def deal(rng):
    table = {}
    for signs in ([s for s in key if s in VOWELS], [s for s in key if s not in VOWELS]):
        sets = [key[s] for s in signs]
        rng.shuffle(sets)
        table |= dict(zip(signs, sets))
    return table


if __name__ == "__main__":
    rng = random.Random(1914)
    real = sum(hit(w, key) for w in words)
    null = sorted(sum(hit(w, t) for w in words) for t in (deal(rng) for _ in range(2000)))
    print(f"{real} of {len(words)} groups with the key; random keys: mean {sum(null) / len(null):.1f}, highest {null[-1]}")
