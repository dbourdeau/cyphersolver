"""Replay the postcard from the transcription and the key, in physical row order."""

import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.tsv", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}


def lines(name):
    return (HERE / name).read_text(encoding="utf-8").splitlines()


def mechanical():
    key = {row["sign"]: row["plain"] for row in csv.DictReader(lines(SOURCES["key"]), delimiter="\t")}
    result = []
    for line in lines(SOURCES["transcription"]):
        label, groups, cuts = line.split("\t")
        words = [word.split(".") for word in cuts.split()]
        for group, word in zip(groups.split(), words, strict=True):
            if group.replace("[", "").replace("]", "") != "".join(word):
                raise ValueError(f"{label}: proposed cuts change {group}")
        result.append((label, [[(s, key.get(s)) for s in word] for word in words]))
    return result


def reading():
    rows = [s[2:].removesuffix("\\") for s in lines(SOURCES["reading"]) if s.startswith("> ")]
    return dict(zip((label for label, _ in mechanical()), rows, strict=True))


def files():
    literal = []
    pairs = ["# model: de-modern", "# source: transcription.tsv and key.tsv", "# note: Entire cipher message, in row order."]
    for label, words in mechanical():
        literal.append(" ".join("".join(v or "?" for _, v in word) for word in words))
        pairs.extend(s + "\t" + (v or "?") for word in words for s, v in word)
    return {"decryption.txt": literal, "validation.tsv": pairs}


if __name__ == "__main__":
    for name, rows in files().items():
        if rows != lines(name):
            raise SystemExit(f"Mismatch in {name}")
    words = re.sub(r"-\s+", "", " ".join(reading().values())).split()
    words = [word for word in words if any(c.isalpha() for c in word) or "[" in word]
    holes = sum("[" in word for word in words)
    text = json.loads("\n".join(lines("profile.json")))["outcome"]["texts"][0]
    if (len(words), holes) != (text["cipher_words"], text["holes"]):
        raise SystemExit("Check word counts against profile.json")
    print(f"{len(words) - holes} of {len(words)} cipher words, {holes} holes. Files match.")
