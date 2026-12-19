"""Replay adapter (docs/_replay.py): Meister's key no. 55 (key_meister55.tsv) on the three cipher lines of the copy of
Cardinal Salviati's letter to Francesco Olivo, 14 October 1547 (catalogue 2564, ASF MdP 385 c. 49r), compared with
reading.md.

Segmentation (as in issue #2706): figures are read in pairs, except the single 8 (b) and the three dotted signs
(9' = ss, 0' = tt, 8' 7 = che). A figure 8 is taken alone when the pair it would start is not in the key.

    python replay.py            print the key output line by line
    python replay.py --write    also write decryption.txt
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False          # the figures run on; words are counted over the reading
POLYPHONY = {}
SOURCES = {"key": "key_meister55.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def key_table():
    with open(HERE / "key_meister55.tsv", encoding="utf-8") as f:
        return {r["sign"]: r["value"] for r in csv.DictReader(f, delimiter="\t", quoting=3)}


def lines():
    out = []
    for s in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if s.strip() and not s.startswith("#"):
            label, figs = s.split(" ", 1)
            out.append((label, figs.split()))
    return out


def units(figs, key):
    """-> [(unit, value)]; value None when the key has no value."""
    out, i = [], 0
    while i < len(figs):
        t = figs[i]
        if t in ("9'", "0'"):
            out.append((t, key[t])); i += 1; continue
        if t == "8'" and i + 1 < len(figs) and figs[i + 1] == "7":
            out.append(("87'", key["87'"])); i += 2; continue
        if i + 1 < len(figs) and not figs[i + 1].endswith("'") and (t + figs[i + 1]) in key:
            out.append((t + figs[i + 1], key[t + figs[i + 1]])); i += 2; continue
        if t == "8":
            out.append(("8", key["8"])); i += 1; continue
        pair = t + (figs[i + 1] if i + 1 < len(figs) else "")
        out.append((pair, None)); i += 2
    return out


def mechanical():
    key = key_table()
    return [(label, [units(figs, key)]) for label, figs in lines()]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^- (R\d): ⟦([^⟧]+)⟧", text, re.M)}


if __name__ == "__main__":
    rows = []
    for label, words in mechanical():
        us = words[0]
        out = "".join("?" if v is None else v for _, v in us)
        rows.append(f"{label}\t{' '.join(u for u, _ in us)}\t{out}")
        print(f"{label} ({len(us)} units): {out}")
    if "--write" in sys.argv:
        (HERE / "decryption.txt").write_text(
            "# Meister no. 55 applied unchanged to transcription.txt (replay.py --write).\n"
            "# line\tunits (figure pairs, the single 8, the dotted signs)\tkey output\n" + "\n".join(rows) + "\n",
            encoding="utf-8")
