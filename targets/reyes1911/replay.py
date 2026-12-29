#!/usr/bin/env python3
"""Key replay module for reyes1911 (cat. #13098, t1 + t2)."""
from __future__ import annotations
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY: dict[str, list[str]] = {
    "0": ["j"],
    "1": ["a", "k", "l", "s"],
    "2": ["b", "t", "u"],
    "3": ["c", "m"],
    "4": ["d", "n", "v"],
    "5": ["e", "n", "w", "x"],
    "6": ["f", "o", "y"],
    "7": ["g", "p", "z"],
    "8": ["h", "q"],
    "9": ["i", "r"],
}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt and beling_t2/transcription.txt",
    "reading": "reading.md and beling_t2/reading.md",
}


def _load_key() -> dict[str, str]:
    kv: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("code\t"):
            continue
        parts = ln.split("\t")
        if len(parts) >= 2:
            kv[parts[0].strip()] = parts[1].strip().lower()
    return kv


def _load_runs(path: Path, prefix: str) -> list[tuple[str, list[str]]]:
    runs: list[tuple[str, list[str]]] = []
    cur: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        for part in re.split(r"(\{[^}]*\})", s):
            part = part.strip()
            if not part:
                continue
            if part.startswith("{") and part.endswith("}"):
                if cur:
                    runs.append((f"{prefix}{len(runs) + 1:02d}", cur))
                    cur = []
            else:
                digs = re.findall(r"\d", part)
                if digs:
                    cur.extend(digs)
    if cur:
        runs.append((f"{prefix}{len(runs) + 1:02d}", cur))
    return runs


def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    key = _load_key()
    out = []
    for path, prefix in [(HERE / "transcription.txt", "R"), (HERE / "beling_t2" / "transcription.txt", "T2R")]:
        for label, digs in _load_runs(path, prefix):
            word = [(d, key.get(d)) for d in digs]
            out.append((label, [word]))
    return out


def reading() -> dict[str, str]:
    out = {}
    for tpath, rpath, prefix in [
        (HERE / "transcription.txt", HERE / "reading.md", "R"),
        (HERE / "beling_t2" / "transcription.txt", HERE / "beling_t2" / "reading.md", "T2R"),
    ]:
        txt = rpath.read_text(encoding="utf-8")
        body = txt[txt.index("## Reading"):]
        spans = re.findall(r"⟦([^⟧]+)⟧", body)
        runs = _load_runs(tpath, prefix)
        assert len(spans) == len(runs), f"Expected {len(runs)} cipher spans in {rpath.name}, got {len(spans)}"
        for (label, _), sp in zip(runs, spans):
            out[label] = " ".join(sp.split())
    return out
