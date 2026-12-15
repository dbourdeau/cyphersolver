"""Cyphersolver replay adapter for a postcard written in a sign alphabet."""

import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.json", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}


def rows(name):
    return (HERE / name).read_text(encoding="utf-8").splitlines()


def mechanical():
    key = json.loads((HERE / SOURCES["key"]).read_text(encoding="utf-8"))
    return [
        (
            f"L{number}",
            [[(sign, key.get(sign)) for sign in word]
             for span in re.findall(r"\{([^}]+)\}", row) for word in span.split()],
        )
        for number, row in enumerate(
            (line for line in rows(SOURCES["transcription"]) if "{" in line), 1
        )
    ]


def reading():
    lines = [
        row.removeprefix("> ").removesuffix("<br>")
        for row in rows(SOURCES["reading"])
        if row.startswith("> ")
    ]
    # Any ordinary handwriting is omitted from key replay only.
    mixed = "*" in "".join(lines)
    if not mixed:
        lines = lines[1:]
    return {
        f"L{number}": (
            " ".join(re.findall(r"\*([^*]+)\*", row)) if mixed else row
        ).replace("[?]", "[…]")
        for number, row in enumerate(lines, 1)
    }
