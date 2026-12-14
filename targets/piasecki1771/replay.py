#!/usr/bin/env python3
"""Key replay module for piasecki1771 (#4980 & #4938, AP Lodz Teki Wessla, 1771).
Conforms to docs/_replay.py: applies locked key.tsv (20x20 4-position 90-deg C4_CCW
turning grille, chronological pass order (3, 0, 2, 1)) to transcription_v26d.txt and
compares against reading_4980.md (4 spans) + reading_4938.md (2 spans).
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_v26d.txt",
    "reading": "reading_4980.md + reading_4938.md",
}
CHRON_ORDER = (3, 0, 2, 1)


def _fold_len(s: str) -> int:
    n = 0
    for c in unicodedata.normalize("NFD", s.lower()):
        if c.isascii() and c.isalpha():
            n += 1
    return max(1, n)


def _load_key() -> list[list[int]]:
    g: list[list[int]] = []
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("row\t"):
            continue
        parts = ln.split("\t")
        g.append([int(x) for x in parts[1:21]])
    assert len(g) == 20 and all(len(r) == 20 for r in g)
    return g


def _load_grid() -> dict[str, dict[str, dict[int, list[str]]]]:
    docs: dict[str, dict[str, dict[int, list[str]]]] = {"4980": {}, "4938": {}}
    for ln in (HERE / "transcription_v26d.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("{"):
            continue
        parts = ln.split("\t")
        if len(parts) < 21:
            continue
        doc_id, pname, rtag = parts[0].split("_")
        docs[doc_id].setdefault(pname, {})[int(rtag.lstrip("R"))] = parts[1:21]
    return docs


def _segment_labels() -> list[tuple[str, str, str]]:
    docs = _load_grid()
    out = []
    for doc_id in ("4980", "4938"):
        for pname in sorted(docs[doc_id]):
            out.append((f"{doc_id}_{pname}", doc_id, pname))
    return out


def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    g = _load_key()
    docs = _load_grid()
    out = []
    for label, doc_id, pname in _segment_labels():
        rmap = docs[doc_id][pname]
        max_r = max(rmap)
        word: list[tuple[str, str | None]] = []
        for pid in CHRON_ORDER:
            for r in range(1, max_r + 1):
                row = rmap[r]
                for c in range(20):
                    if g[r - 1][c] == pid and row[c] and row[c] != "_":
                        word.append((f"R{r:02d}C{c+1:02d}", row[c]))
        out.append((label, [word]))
    return out


def reading() -> dict[str, str]:
    s80 = re.findall(r"⟦([^⟧]+)⟧", (HERE / "reading_4980.md").read_text(encoding="utf-8"))
    s38 = re.findall(r"⟦([^⟧]+)⟧", (HERE / "reading_4938.md").read_text(encoding="utf-8"))
    spans = s80 + s38
    labels = [lbl for lbl, _, _ in _segment_labels()]
    assert len(spans) == len(labels), f"Expected {len(labels)} cipher spans, got {len(spans)}"
    out: dict[str, str] = {}
    for lbl, sp in zip(labels, spans):
        s = re.sub(r"\[\?([^\]]+)\]", lambda m: "#" * _fold_len(m.group(1)), sp)
        out[lbl] = " ".join(s.split())
    return out
