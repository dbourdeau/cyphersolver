#!/usr/bin/env python3
"""Key replay module for Cyphersolver Catalogue No. 2565 (pentz1630, Rigsarkivet unit 274999 images 2-3)."""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key() -> dict[str, str]:
    k: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        code, val = ln.split("\t", 1)
        k[code.strip()] = val.strip()
    return k


def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    key = _load_key()
    pages: dict[str, list[list[tuple[str | None, str | None]]]] = {"p1": [], "p2": []}
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        lid, body = ln.split(" ", 1)
        if "_L" not in lid:
            continue
        pg = "p1" if lid.startswith("p1_") else "p2"
        for tok in body.split():
            if tok.startswith("{") and tok.endswith("}"):
                pages[pg].append([(None, tok[1:-1])])
            elif tok.isdigit():
                if tok in key:
                    v = key[tok]
                    pages[pg].append([(tok, "" if v == "-" else v)])
                else:
                    pages[pg].append([(tok, None)])
            # Cancelled scribe blots [del:??] are omitted from mechanical cipher units so surrounding words stay intact
    return [("p1", pages["p1"]), ("p2", pages["p2"])]


def reading() -> dict[str, str]:
    res: dict[str, str] = {}
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- `(p[12])`:\s*(.+)$", ln.strip())
        if not m:
            continue
        lid, txt = m.group(1), m.group(2)
        txt = txt.replace("⟦", "").replace("⟧", "")
        # Each unread cipher word [?...] maps to a SINGLE [..] hole (never multiplied by character length)
        txt = re.sub(r"\[\?[^\]]*\]", "[..]", txt)
        res[lid] = txt
    return res
