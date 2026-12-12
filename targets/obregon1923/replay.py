#!/usr/bin/env python3
"""Key replay module for obregon1923 (#5510, FAPECFT inv. 786 (5), fols. 241-243, 14 Nov 1923).
Conforms to docs/_replay.py: applies key.tsv (20-letter monoalphabetic substitution)
to transcription.txt (139 cipher characters) and compares against the ⟦...⟧ span in reading.md.
"""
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
    kv: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        code, val = ln.split("	")[:2]
        kv[code.strip()] = val.strip()
    return kv


def _load_chars() -> list[str]:
    chars: list[str] = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        cleaned = re.sub(r"\{[^}]*\}", " ", s)
        for tok in cleaned.split():
            letters = re.sub(r"[^A-Za-z]", "", tok).lower()
            chars.extend(list(letters))
    return chars


def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    key = _load_key()
    chars = _load_chars()
    word = [(c, key.get(c)) for c in chars]
    return [("R01", [word])]


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    body = txt[txt.index("## Telegram Body"):txt.index("## Apparatus")]
    spans = re.findall(r"⟦([^⟧]+)⟧", body)
    assert len(spans) == 1, f"Expected 1 cipher span, got {len(spans)}"
    return {"R01": " ".join(spans[0].split())}
