"""Replay the postcard from the transcription and the key, in physical row order."""

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.tsv", "reading": "reading.md"}
DIVIDED = False
POLYPHONY = {}
PASSAGES = [('R', 1, 12), ('R', 13, 19), ('R', 20, 22)]


def lines(name):
    return (HERE / name).read_text(encoding="utf-8").splitlines()


def physical():
    key = {row["sign"]: row["plain"] for row in csv.DictReader(lines(SOURCES["key"]), delimiter="\t")}
    result = []
    for line in lines(SOURCES["transcription"]):
        label, text = line.split("\t")
        # An X records the pair of dots above a low point. Keep the compound unvalued.
        text = text.replace("¿", "").replace(",", "")
        words = [re.findall(r"\.X|.", g) for g in text.split()]
        result.append((label, [[(s, key.get(s)) for s in word] for word in words]))
    return result


def mechanical():
    """Join rows within a passage for replay, retaining the literal rows in files()."""
    grouped = []
    rows = dict(physical())
    for label, start, end in PASSAGES:
        words = []
        for i in range(start, end + 1):
            words.extend(rows.pop(label + str(i)))
        grouped.append((f"{label}{start}–{end}", words))
    if rows:
        raise ValueError(f"Uncovered lines: {list(rows)}")
    return grouped


def reading():
    rows = [s[2:] for s in lines(SOURCES["reading"]) if s.startswith("> ")]
    return dict(zip((label for label, _ in mechanical()), rows, strict=True))


def files():
    literal = []
    pairs = ["# model: de-modern", "# source: transcription.tsv and key.tsv", "# note: Entire cipher message, in row order."]
    for label, words in physical():
        literal.append(" ".join("".join(v or "?" for _, v in word) for word in words))
        pairs.extend(s + "\t" + (v or "?") for word in words for s, v in word)
    return {"decryption.txt": literal, "validation.tsv": pairs}


if __name__ == "__main__":
    for name, rows in files().items():
        if rows != lines(name):
            raise SystemExit(f"Mismatch in {name}")
    words = " ".join(reading().values()).split()
    words = [word for word in words if any(c.isalpha() for c in word) or "[" in word]
    holes = sum("[" in word for word in words)
    text = json.loads("\n".join(lines("profile.json")))["outcome"]["texts"][0]
    if (len(words), holes) != (text["cipher_words"], text["holes"]):
        raise SystemExit("Check word counts against profile.json")
    print(f"{len(words) - holes} of {len(words)} cipher words, {holes} holes. Files match.")
