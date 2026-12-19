"""Replay adapter (docs/_replay.py): the labels matched to Mikel García Larragan's reconstruction of the Siruela cipher
(key_siruela1644.tsv) on the two cipher runs of Philip IV's letter to Velada, 17 Dec 1640 (catalogue 372, KHA
G016-A0572 scan 1), compared with the literal reading in reading.md. The five open labels (Lon=, Y, 121, 80, ff) have
no value in the table: the replay gives them none, and the reading shows them as holes [..].

    python replay.py            print the key output
    python replay.py --write    also write decryption.txt
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # runs are continuous; words are counted over the reading
POLYPHONY = {}
SOURCES = {"key": "key_siruela1644.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def key_table():
    with open(HERE / "key_siruela1644.tsv", encoding="utf-8") as f:
        return {r["sign"]: r["value"] for r in csv.DictReader(f, delimiter="\t", quoting=3)}


def lines():
    out = []
    for s in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if s.strip() and not s.startswith("#"):
            label, units = s.split(" ", 1)
            out.append((label, units.split()))
    return out


def mechanical():
    key = key_table()
    out = []
    for label, units in lines():
        w = []
        for u in units:
            v = key[u]
            w.append((u, None if v == "?" else ("" if v == "-" else v)))
        out.append((label, [w]))
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^- Run (A|B): ⟦([^⟧]+)⟧", text, re.M)}


if __name__ == "__main__":
    rows = []
    for label, words in mechanical():
        us = words[0]
        out = " ".join("[" + u + "]" if v is None else (v or "∅") for u, v in us)
        rows.append(f"{label}\t{' '.join(u for u, _ in us)}\t{out}")
        print(f"{label} ({len(us)} units): {out}")
    if "--write" in sys.argv:
        (HERE / "decryption.txt").write_text(
            "# García Larragan's Siruela table applied to transcription.txt (replay.py --write); [label] = no value in the table, ∅ = null.\n"
            "# run\tunits\tkey output, unit by unit\n" + "\n".join(rows) + "\n", encoding="utf-8")
