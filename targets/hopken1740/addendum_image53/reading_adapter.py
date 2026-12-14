"""Adapter for the repository's docs/_replay.py, scoped to the new opening."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from replay import KEY_FILES, compare_witnesses, load_key

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading_sv.txt",
}


def mechanical():
    _, rows = compare_witnesses()
    base = load_key(*KEY_FILES[0])
    for side in ("L", "R"):
        units = []
        for (leaf, _), tokens in rows.items():
            if leaf != side:
                continue
            for token in tokens:
                if token.isdecimal():
                    units.append((token, base.get(token, (None, ""))[0]))
                elif token != "[bl]":  # The doubled tall stroke has no established reading.
                    units.append((None, token[1:-1].replace("_", " ")))
        yield side, [units]


def reading():
    text = (HERE / SOURCES["reading"]).read_text()
    parts = re.split(r"^## (?:Left|Right) page$", text, flags=re.M)
    return dict(zip(("L", "R"), parts[1:]))
