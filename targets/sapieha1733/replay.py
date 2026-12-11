#!/usr/bin/env python3
"""Key replay module for Cyphersolver Catalogue Nos. 4833 & 4834 (sapieha1733)."""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = True
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_4833.txt + transcription_4834.txt",
    "reading": "reading.md",
}


def _load_key() -> dict[str, str]:
    k: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        code, val = ln.split("\t", 1)
        if code.strip() == "code":
            continue
        k[code.strip()] = val.strip()
    return k


def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    key = _load_key()
    out = []
    for fn in ("transcription_4833.txt", "transcription_4834.txt"):
        for ln in (HERE / fn).read_text(encoding="utf-8").splitlines():
            if not ln.strip() or ln.startswith("#"):
                continue
            lid, body = ln.split(" ", 1)
            if lid.endswith("_H01") or lid.endswith("_C01") or lid.endswith("_C02"):
                continue
            words = []
            for rw in body.split():
                if rw == "-":
                    continue
                if rw.startswith("{") and rw.endswith("}"):
                    words.append([(None, rw[1:-1])])
                    continue
                toks = [t for t in re.split(r"[.\-=]+", rw) if t]
                if not toks:
                    continue
                words.append([(t, key.get(t, None)) for t in toks])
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
