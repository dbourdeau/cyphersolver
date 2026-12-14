#!/usr/bin/env python3
"""Audit the positional table independently of the edition builder and wire script."""
from collections import Counter
import csv
import json
from pathlib import Path
import re
import string
import unicodedata

HERE = Path(__file__).resolve().parent


def records(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def words(text):
    # Treat each prior bracketed expression as one position. Ignore ordinary
    # punctuation before counting the words outside brackets.
    for part in re.split(r"(\[[^\]]*\])", text.replace("-\n", "")):
        if part.startswith("["):
            yield part
        else:
            yield from re.findall(r"[^\W\d_]+", part)


def main():
    cold = HERE / "frozen" / "cold"
    key = records(cold / "INDEPENDENT_KEY.tsv")
    signs = string.ascii_lowercase + string.digits + "[]?"
    mapping = dict.fromkeys(map(ord, signs), "?")
    mapping.update({ord(r["glyph"]): r["reading"] for r in key})
    ink = [None] + ["".join(sign for sign in line if sign in signs)
                    for line in (cold / "COLD.txt").read_text(encoding="utf-8").splitlines()]
    prior = (HERE / "evidence" / "editorial-es.txt").read_text(encoding="utf-8")
    strict = (HERE / "reading.txt").read_text(encoding="utf-8")
    assert len(prior.splitlines()) == len(strict.splitlines()) == len(ink) - 1 == 21
    assert prior.replace("[", "").replace("]", "") == strict.replace("[", "").replace("]", "")
    source_words, strict_words = list(words(prior)), list(words(strict))
    table = records(HERE / "positional.tsv")
    assert len(source_words) == len(strict_words) == len(table) == 196

    row_number = 1
    folds = Counter()
    excluded = set()
    crosslines = set()
    for i, (r, original, marked) in enumerate(zip(table, source_words, strict_words), 1):
        assert int(r["id"]) == i
        nums = [int(s) for s in r["row"].split("-")]
        assert row_number == nums[0], (i, row_number, nums)
        cipher = r["cipher"]
        if len(nums) == 2:
            assert nums[1] == row_number + 1 and cipher.startswith(ink[row_number])
            assert len(cipher) > len(ink[row_number])
            crosslines.add((row_number, nums[1]))
            cipher = cipher[len(ink[row_number]):]
            ink[row_number] = ""
            row_number += 1
        assert cipher and ink[row_number].startswith(cipher), (i, row_number, cipher)
        ink[row_number] = ink[row_number][len(cipher):]
        if not ink[row_number]:
            row_number += 1

        assert original == r["prior_es"] and marked == r["strict_es"]
        predicted = r["cipher"].translate(mapping)
        assert predicted == r["cold"]
        expected = unicodedata.normalize("NFD", original.casefold()).encode("ascii", "ignore").decode("ascii")
        if original.startswith("["):
            assert marked == original
            state = "editorial hole"
        elif predicted == expected:
            assert marked == original
            state = "exact"
        else:
            assert marked == "[" + original + "]"
            state = "cold mismatch"
        if state != "exact":
            excluded.add(i)
        assert r["status"] == state, i
        folds[state] += 1

    assert row_number == len(ink) and not any(ink)
    assert crosslines == {(1, 2), (2, 3), (5, 6), (8, 9), (11, 12)}
    assert folds == {"exact": 123, "editorial hole": 34, "cold mismatch": 39}
    en = (HERE / "translation.md").read_text(encoding="utf-8").split("**Rows", 1)[1]
    ids = [int(i) for i in re.findall(r"\[\?(\d+)\]", en)]
    assert len(ids) == len(excluded) and set(ids) == excluded
    profile = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    text = profile["outcome"]["texts"][0]
    assert text["holes"] == len(excluded)
    assert text["cipher_words"] == len(table)
    print("Independent full-row coverage verified for all 196 positions and all 21 baselines.")
    print("123 exact cold readings, 39 newly marked Spanish mismatches, 34 retained holes.")
    print("All 73 excluded positions have a unique numbered English gap.")


if __name__ == "__main__":
    main()
