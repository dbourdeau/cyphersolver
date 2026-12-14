#!/usr/bin/env python3
"""Replay the recorded reciprocal alphabet, with the DB repo replay adapter."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "ciphers/286.txt",
    "reading": "evidence/passages.tsv",
}


def rows(filename):
    with (ROOT / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def keys():
    result = {"286": {}}
    for row in rows("key.tsv"):
        key = result[row["telegram"]]
        first, second = row["pair"]
        if first == second or first in key or second in key:
            raise ValueError(f"Non-reciprocal or repeated pair: {row}")
        key.update({first: second, second: first})
    return result


def transcripts():
    for telegram in ("286",):
        source = (ROOT / f"ciphers/{telegram}.txt").read_text(encoding="utf-8")
        source = re.sub(r"(?m)^#.*\n?", "", source).strip()
        for letter, block in zip("abc", re.split(r"\n\s*\n", source)):
            yield f"{telegram}-{letter}", re.sub(r"\s+", "", block).lower()


def mechanical():
    alphabets = keys()
    for label, run in transcripts():
        key = alphabets[label.split("-")[0]]
        yield label, [[(letter, key.get(letter)) for letter in run]]


def reading():
    return {row["run"]: row["reading"] for row in rows("evidence/passages.tsv")}


if __name__ == "__main__":
    for label, words in mechanical():
        print(label, "".join(value or "?" for word in words for _, value in word), sep="\t")
