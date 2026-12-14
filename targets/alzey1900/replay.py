"""Cyphersolver replay adapter for the two postcard faces."""
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {
    "key": "key.tsv",
    "transcription": ["alzey-cipher.txt", "rose-cipher.txt"],
    "reading": ["alzey-reading.md", "rose-reading.md"],
}
WITNESSES = ("alzey", "rose")


def key_table():
    with (HERE / "key.tsv").open(encoding="utf-8") as stream:
        return {row["glyph"]: row["letter"]
                for row in csv.DictReader(stream, delimiter="\t")}


def lines(name):
    return [row for row in (HERE / name).read_text(encoding="utf-8").splitlines() if row.strip()]


def glyphs(segment):
    return re.sub(r"\[[^\]]*\]", "?", segment).replace("+", "")


def mechanical():
    key = key_table()
    for witness in WITNESSES:
        for number, row in enumerate(lines(f"{witness}-cipher.txt"), 1):
            words = [[(sign, key.get(sign)) for sign in glyphs(word)] for word in row.split()]
            yield f"{witness}.{number}", words


def reading():
    return {f"{witness}.{number}": row
            for witness in WITNESSES
            for number, row in enumerate(lines(f"{witness}-reading.md"), 1)}


def literal(witness):
    rows = []
    for label, words in mechanical():
        if label.startswith(witness + "."):
            rows.append(" ".join("".join(value or "?" for _, value in word) for word in words))
    return "\n".join(rows) + "\n"
