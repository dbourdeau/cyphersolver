"""Test both proposed vowel shifts against the Milan heading and project lexicons."""

import gzip
import json
from itertools import product
from pathlib import Path
from string import ascii_lowercase


def preimages(ciphertext, key):
    options = [
        [letter for letter in ascii_lowercase if letter.translate(key) == symbol]
        for symbol in ciphertext
    ]
    return {"".join(letters) for letters in product(*options)}


def main():
    here = Path(__file__).resolve().parent
    heading = (here / "heading_cipher.txt").read_text().strip()
    all_candidates = set()
    for i_symbol in "kl":
        key = str.maketrans("aeiou", f"bf{i_symbol}px")
        if i_symbol == "k":
            # St. Gallen, Cod. Sang. 626, p. 313a. Both consonantal k's survive.
            assert "ekkart".translate(key) == "fkkbrt"
        for seventh in "rxt":
            trial = heading[:6] + seventh + heading[7:]
            candidates = preimages(trial, key)
            assert all(word.translate(key) == trial for word in candidates)
            all_candidates.update(candidates)
            print(f"i -> {i_symbol}, {trial}: {len(candidates)} strings")

    print(f"Distinct across trials: {len(all_candidates)}")
    for lang in ("la", "it"):
        path = here.parents[1] / "lang" / "lexicons" / f"{lang}.json.gz"
        with gzip.open(path, "rt", encoding="utf-8") as source:
            words = set(json.load(source))
        single = sorted(all_candidates & words)
        split = sorted(
            (word[:n], word[n:])
            for word in all_candidates
            for n in range(2, len(word) - 1)
            if word[:n] in words and word[n:] in words
        )
        print(f"{lang} ({len(words)} entries): whole words {single}, two words {split}")


if __name__ == "__main__":
    main()
