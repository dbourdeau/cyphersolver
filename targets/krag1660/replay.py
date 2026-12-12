#!/usr/bin/env python3
"""Key replay module for Cyphersolver Catalogue No. 5490 (krag1660, Frames 21r-22l, page-level continuous streams)."""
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
        if lid in ("p1_H01", "p1_M01", "p2_C01", "p2_C02"):
            continue
        pg = "p1" if lid.startswith("p1_") else "p2"
        for rw in body.split():
            if rw.startswith("{") and rw.endswith("}"):
                pages[pg].append([(None, rw[1:-1])])
                continue
            toks = [t for t in rw.split(".") if t.isdigit()]
            if not toks:
                continue
            unit_list = []
            for t in toks:
                if t in key:
                    v = key[t]
                    unit_list.append((t, "" if v == "-" else v))
                else:
                    unit_list.append((t, None))
            pages[pg].append(unit_list)
    return [("p1", pages["p1"]), ("p2", pages["p2"])]


def reading() -> dict[str, str]:
    res: dict[str, str] = {}
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- `(p[12])`:\s*(.+)$", ln.strip())
        if not m:
            continue
        lid, txt = m.group(1), m.group(2)
        txt = txt.replace("⟦", "").replace("⟧", "")
        txt = re.sub(r"\[\?([a-zA-Z]+)\]", lambda mm: " ".join(["[..]"] * len(mm.group(1))), txt)
        txt = re.sub(r"\[\?[^\]]+\]", "[..]", txt)
        res[lid] = txt
    return res
