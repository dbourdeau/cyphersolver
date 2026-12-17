#!/usr/bin/env python3
"""Key replay module for obregon1916_calles (#5774, FAPECFT inv. 81, fol. 35, 10 May 1916)."""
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
        if not ln.strip() or ln.startswith("#") or "\t" not in ln:
            continue
        k, v = ln.split("\t")[:2]
        kv[k.strip()] = v.strip().lower()
    return kv


def _load_runs() -> list[tuple[str, list[str]]]:
    runs: list[tuple[str, list[str]]] = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        for part in re.split(r"(\{[^}]*\})", s):
            part = part.strip()
            if not part or (part.startswith("{") and part.endswith("}")):
                continue
            toks = re.findall(r"\b\d{2}\b", part)
            if toks:
                runs.append((f"R{len(runs) + 1:02d}", toks))
    return runs


def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    key = _load_key()
    out = []
    for label, toks in _load_runs():
        word = [(t, key.get(t)) for t in toks]
        out.append((label, [word]))
    return out


def reading() -> dict[str, str]:
    lines = [ln for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines() if not ln.strip().startswith("#")]
    txt = re.sub(r"<!--.*?-->", "", "\n".join(lines), flags=re.S)
    spans = re.findall(r"⟦(.*?)⟧", txt, flags=re.S)
    return {f"R{i + 1:02d}": s.strip() for i, s in enumerate(spans)}
