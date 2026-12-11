#!/usr/bin/env python3
"""Key replay module for Cyphersolver Catalogue No. 5490 (krag1660)."""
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
    out = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        lid, body = ln.split(" ", 1)
        if lid in ("p1_H01", "p1_M01"):
            continue
        words = []
        for rw in body.split():
            if rw.startswith("{") and rw.endswith("}"):
                words.append([(None, rw[1:-1])])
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
            words.append(unit_list)
        out.append((lid, words))
    return out


def reading() -> dict[str, str]:
    res: dict[str, str] = {}
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- `([^`]+)`:\s*(.+)$", ln.strip())
        if not m:
            continue
        lid, txt = m.group(1), m.group(2)
        txt = txt.replace("⟦", "").replace("⟧", "")
        txt = re.sub(r"\[\?[^\]]+\]", "[..]", txt)
        res[lid] = txt
    return res
