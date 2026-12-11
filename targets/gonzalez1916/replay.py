#!/usr/bin/env python3
"""Key replay module for gonzalez1916 (#5760, FAPECFT inv. 79, fols. 37-39, 8 May 1916).
Conforms to docs/_replay.py: applies key.tsv (4-band shifted alphabet Q, J, S, V)
to transcription.txt (12 cipher runs, 186 tokens) and compares against the 12 ⟦...⟧ spans in reading.md.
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


def _load_runs() -> list[tuple[str, list[str]]]:
    runs: list[tuple[str, list[str]]] = []
    cur: list[str] = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        for part in re.split(r"(\{[^}]*\})", s):
            part = part.strip()
            if not part:
                continue
            if part.startswith("{") and part.endswith("}"):
                inner = part[1:-1].strip()
                if re.fullmatch(r"\.+[23]\.+", inner):
                    continue
                if cur:
                    runs.append((f"R{len(runs) + 1:02d}", cur))
                    cur = []
            else:
                toks = re.findall(r"\b\d{2}\b", part)
                if toks:
                    cur.extend(toks)
    if cur:
        runs.append((f"R{len(runs) + 1:02d}", cur))
    return runs


def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    key = _load_key()
    out = []
    for label, toks in _load_runs():
        word = [(t, key.get(t)) for t in toks]
        out.append((label, [word]))
    return out


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    body = txt[txt.index("## Telegram Body"):txt.index("## Apparatus")]
    spans = re.findall(r"⟦([^⟧]+)⟧", body)
    runs = _load_runs()
    assert len(spans) == len(runs), f"Expected {len(runs)} cipher spans, got {len(spans)}"
    return {label: " ".join(sp.split()) for (label, _), sp in zip(runs, spans)}
