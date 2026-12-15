#!/usr/bin/env python3
"""Replay the Piasecki 20×20 grille in chronological order on six letters."""
from __future__ import annotations

import csv
import re
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
ORIGINAL = ("4980", "4938")
ADDED = {"4937": (20,), "4939": (20,), "4679": (20, 7), "4681": (20, 20)}
GRIDS = ["transcription_v26d.txt"] + [f"transcription_{n}.txt" for n in ADDED]
SOURCES = {
    "key": "key.tsv",
    "transcription": " + ".join(GRIDS),
    "reading": " + ".join(f"reading_{n}.md" for n in (*ORIGINAL, *ADDED)) + " + wessel_gaps.tsv",
}
CHRON_ORDER = (3, 0, 2, 1)


def _fold_len(s: str) -> int:
    # Match docs/_replay.fold, which drops digits and non-ASCII base letters.
    return sum(c.isascii() and c.isalpha() for c in unicodedata.normalize("NFD", s.lower()))


def _load_key() -> list[list[int]]:
    rows = [ln.split("\t")[1:] for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()
            if ln.startswith("R")]
    assert len(rows) == 20 and all(len(row) == 20 for row in rows)
    return [list(map(int, row)) for row in rows]


def _load_grid(blind=False):
    pages = {}
    for name in GRIDS:
        if blind and name != GRIDS[0]:
            name = name.replace(".txt", "_blind.txt")
        for ln in (HERE / name).read_text(encoding="utf-8").splitlines():
            if not ln.strip() or ln.startswith(("#", "{")):
                continue
            tag, *row = ln.split("\t")
            label, rtag = tag.rsplit("_", 1)
            rows = pages.setdefault(label, {})
            r = int(rtag.lstrip("R"))
            assert len(row) == 20 and r not in rows, tag
            rows[r] = row
    for n, sizes in ADDED.items():
        for i, count in enumerate(sizes, 1):
            assert sorted(pages[f"{n}_p{i}"]) == list(range(1, count + 1))
    return pages


def project(rows, key):
    for pid in CHRON_ORDER:
        for r in sorted(rows):
            for c, cell in enumerate(rows[r], 1):
                if key[r - 1][c - 1] == pid:
                    yield pid, f"R{r:02d}C{c:02d}", cell


def polish(s):
    # Otherwise the ASCII checker drops ł, even if it is the only masked
    # part of a cell (#4679 p1 R06C03). Strict spelling retains both forms.
    return s.replace("ł", "l").replace("Ł", "L")


def mechanical():
    key = _load_key()
    pages = _load_grid()
    out = []
    for n in (*ORIGINAL, *ADDED):
        for label in sorted(k for k in pages if k.startswith(n + "_")):
            cells = []
            for _, pos, cell in project(pages[label], key):
                if not cell or cell == "_":
                    continue
                if n in ADDED:
                    cell = polish(cell)
                    if cell == "[del]" or not _fold_len(cell):
                        continue
                cells.append((pos, cell))
            out.append((label, [cells]))
    return out


def spelling(text):
    return "".join(c for c in unicodedata.normalize("NFC", text.lower()) if c.isalnum())


def entries(label, span, gaps):
    """Each editorial token paired with its literal source, including opaque runs."""
    j = 0
    for token in re.findall(r"\[[^]]+\]|[^\W\d_]+", span):
        if token.startswith("["):
            j += 1
            gap = gaps[label, j]
            assert gap["mark"] == token, (label, j, token)
            yield token, gap["source"]
        else:
            yield token, spelling(token)
    assert j == sum(page == label for page, _ in gaps), label


def gap_table():
    with (HERE / "wessel_gaps.tsv").open(encoding="utf-8") as f:
        return {(r["page"], int(r["gap"])): r for r in csv.DictReader(f, delimiter="\t")}


def spans():
    pages = _load_grid()
    for n in (*ORIGINAL, *ADDED):
        md = (HERE / f"reading_{n}.md").read_text(encoding="utf-8")
        pieces = re.findall(r"⟦([^⟧]+)⟧", md)
        labels = sorted(k for k in pages if k.startswith(n + "_"))
        assert len(pieces) == len(labels), n
        yield from zip(labels, pieces)


def reading():
    out = {}
    gaps = gap_table()
    for label, span in spans():
        if label.split("_")[0] in ORIGINAL:
            # Retain the original adapter's treatment of #4980 and #4938.
            s = re.sub(r"\[\?([^\]]+)\]", lambda m: "#" * max(1, _fold_len(m[1])), span)
            out[label] = " ".join(s.split())
        else:
            # The mask has the width of the *source*, even for longer restorations.
            out[label] = " ".join("#" * _fold_len(polish(src)) if tok.startswith("[") else polish(tok)
                                  for tok, src in entries(label, span, gaps))
    return out
