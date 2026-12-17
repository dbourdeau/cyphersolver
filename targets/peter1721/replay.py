#!/usr/bin/env python3
"""Check the letter's replay directly in Cyrillic, with explicit uncertainty."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tsv(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


# Adapter for docs/_replay.py. That comparator keeps only ASCII letters, so each Cyrillic letter is
# written as a fixed two-letter code from a-h (brackets and word breaks of the reading are kept).
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.tsv", "reading": "reading.md"}
ALPHABET = "абвгдежзийклмнопрстуфхцчшщъыьэюя"


def encode(text):
    out = []
    for char in text.lower():
        if char in ALPHABET:
            n = ALPHABET.index(char)
            out.append("abcdefgh"[n // 8] + "abcdefgh"[n % 8])
        else:
            out.append(char)
    return "".join(out)


def mechanical():
    """One run of signs: pen gaps are not word divisions. The overwritten sign has no value."""
    key = {row["sign"]: row["reading"] for row in tsv("key.tsv")}
    signs = [char for row in tsv("transcription.tsv") for char in row["cipher"] if char not in " ^"]
    return [("1", [[(c, None if key[c] == "·" else encode(key[c])) for c in signs]])]


def reading():
    return {"1": encode((ROOT / "reading.md").read_text(encoding="utf-8").splitlines()[2])}


def check():
    transcription = tsv("transcription.tsv")
    key_rows = tsv("key.tsv")
    key = {row["sign"]: row["reading"] for row in key_rows}
    context = {row["sign"] for row in key_rows if row["basis"].startswith("context")}
    assert len(key) == len(key_rows)
    assert all(len(value) == 1 for value in key.values())
    assert key["?"] == "·"
    assert [int(row["line"]) for row in transcription] == list(range(1, 14))

    table = str.maketrans(key)
    literal = [
        {"line": row["line"], "literal": row["cipher"].translate(table)}
        for row in transcription
    ]
    assert literal == tsv("decryption.tsv")
    source = "".join(row["cipher"] for row in transcription)
    signs = [char for char in source if char not in " ^"]
    assert set(signs) == key.keys()
    counts = Counter(
        "blocked" if sign == "?" else "contextual" if sign in context else "assigned"
        for sign in signs
    )
    assert counts == {"assigned": 329, "contextual": 7, "blocked": 1}
    assert source.count("^") == 3
    literal_letters = "".join(row["literal"] for row in literal)
    assert literal_letters.replace("^", "").replace(" ", "") == "".join(key[s] for s in signs)

    lines = (ROOT / "reading.md").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 3 and lines[0].startswith("# ") and not lines[1]
    words = lines[2].split()
    offset = 0
    holes = 0
    for word in words:
        normalized = word.lower().replace("[и]", "·")
        letters = "".join(char for char in normalized if char.isalpha() or char == "·")
        word_signs = signs[offset : offset + len(letters)]
        assert letters == "".join(key[sign] for sign in word_signs), word
        assert ("·" in letters) == ("[и]" in word), word
        contextual = bool(context.intersection(word_signs))
        assert contextual == word.startswith("[?"), word
        holes += contextual or "·" in letters
        offset += len(letters)
    assert offset == len(signs)

    profile = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    outcome = profile["outcome"]
    entry, = outcome["texts"]
    measured = (len(words) - holes) / len(words)
    assert len(words) == entry["cipher_words"] == 69
    assert holes == entry["holes"] == 8
    assert measured == entry["read_share"] == outcome["fraction_read"]
    assert len(signs) == profile["documents"][0]["length"]["tokens"]
    assert len(key) - 1 == profile["system"]["distinct_symbols"]
    return literal, counts, len(words), holes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--literal", action="store_true", help="print the verified literal TSV")
    arguments = parser.parse_args()
    literal, counts, total, holes = check()
    if arguments.literal:
        print("line\tliteral")
        for row in literal:
            print(row["line"], row["literal"], sep="\t")
        return
    print(f"13 lines, {sum(counts.values())} signs including 3 raised signs")
    print(f"{counts['assigned']} assigned, {counts['contextual']} contextual, {counts['blocked']} blocked")
    print(f"{total - holes}/{total} editorial words counted as read, {holes} bracketed")
    print("Cyrillic reading and literal replay agree at every other position.")


if __name__ == "__main__":
    main()
