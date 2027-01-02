"""Replay the postcard from the transcription and the key, in physical row order."""

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.tsv", "reading": "reading.md"}
DIVIDED = False
POLYPHONY = {}
PASSAGES = [('B', 1, 7), ('A', 1, 25), ('C', 1, 9), ('D', 1, 5), ('E', 1, 3), ('F', 1, 2)]


def lines(name):
    return (HERE / name).read_text(encoding="utf-8").splitlines()


def physical():
    key = {row["sign"]: row["plain"] for row in csv.DictReader(lines(SOURCES["key"]), delimiter="\t")}
    result = []
    for line in lines(SOURCES["transcription"]):
        label, text = line.split("\t")
        words = []
        for group in text.split():
            marks = re.findall(r"""[0-9][,']?"?\??|\?""", group)
            if "".join(marks) != group:
                raise ValueError(f"{label}: unparsed signs in {group}")
            words.append([mark.removesuffix("?") if mark != "?" else mark for mark in marks])
        result.append((label, [[(s, key.get(s)) for s in word] for word in words]))
    return result


def mechanical():
    """Join rows within a passage for replay, retaining the literal rows in files()."""
    grouped = []
    rows = dict(physical())
    for label, start, end in PASSAGES:
        words = []
        for i in range(start, end + 1):
            if label + str(i) in rows:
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
    counts = [sum(map(len, row)) for _, row in physical()]
    print(f"Area from B4 including overlap: {sum(counts[3:])} of {sum(counts)} signs.")
