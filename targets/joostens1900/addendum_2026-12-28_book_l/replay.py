"""Replay adapter for docs/_replay.py on joostens1900/addendum_2026-12-28_book_l (#12351).

Covers ONLY the 10 newly recovered Book L tables in book_l_values.tsv (23/293 units);
all other 270 units are left open as [...].
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "book_l_values.tsv",
    "transcription": "transcription_533.txt",
    "reading": "reading_533.md",
}


def _load_values():
    vals = {}
    with (HERE / "book_l_values.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            vals[row["unit"]] = row["primary_value"]
    return vals


def mechanical():
    vals = _load_values()
    words = []
    for line in (HERE / "transcription_533.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        for tok in s.split():
            if re.fullmatch(r"\d{4}", tok):
                if tok in vals:
                    parts = vals[tok].split()
                    if len(parts) == 1:
                        words.append([(tok, parts[0])])
                    else:
                        words.append([(tok, parts[0])])
                        for p in parts[1:]:
                            words.append([(None, p)])
                else:
                    words.append([(tok, None)])
            else:
                words.append([(None, tok)])
    return [("img533", words)]


def reading():
    lines = (HERE / "reading_533.md").read_text(encoding="utf-8").splitlines()
    body = []
    in_body = False
    for line in lines:
        if line.startswith("## "):
            in_body = True
            continue
        if in_body and line.strip():
            body.append(line.strip())
    return {"img533": " ".join(body)}
