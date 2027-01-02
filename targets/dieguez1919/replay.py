#!/usr/bin/env python3
"""Key replay module for dieguez1919 (cat. #13011)."""
from __future__ import annotations
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

def _load_key() -> dict[str, str]:
    kv: dict[str, str] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("code\t") or ln.startswith("cipher\t"):
            continue
        parts = ln.split("\t")
        if len(parts) >= 2:
            kv[parts[0].strip()] = parts[1].strip().lower()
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
                if cur:
                    runs.append((f"R{len(runs) + 1:02d}", cur))
                    cur = []
            else:
                toks = re.findall(r"[a-z]+", part)
                if toks:
                    cur.extend(toks)
    if cur:
        runs.append((f"R{len(runs) + 1:02d}", cur))
    return runs

def mechanical() -> list[tuple[str, list[list[tuple[str, str | None]]]]]:
    key = _load_key()
    out = []
    for label, toks in _load_runs():
        if DIVIDED:
            words = [[(ch, key.get(ch)) for ch in w] for w in toks]
            out.append((label, words))
        else:
            word = [(t, key.get(t)) for t in toks]
            out.append((label, [word]))
    return out

def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    body = txt[txt.index("## Reading"):]
    spans = re.findall(r"⟦([^⟧]+)⟧", body)
    runs = _load_runs()
    assert len(spans) == len(runs), f"Expected {len(runs)} cipher spans, got {len(spans)}"
    return {label: " ".join(sp.split()) for (label, _), sp in zip(runs, spans)}


# Telegrams added on 2 January 2027: transcription_<id>.txt (clear words in [ ]) against reading_<id>.md.
ADDED = {"153_1-p040": ["key.tsv", "key_added.tsv"]}


def _added():
    import re
    mech, read = [], {}
    for t, keys in ADDED.items():
        k = {}
        for name in keys:
            for l in (HERE / name).read_text(encoding="utf-8").splitlines():
                c = l.split("\t")
                if len(c) > 1 and re.fullmatch(r"\d+|[a-z]", c[0].strip()):
                    k[c[0].strip()] = c[1].strip().lower()
        text = "\n".join(l for l in (HERE / f"transcription_{t}.txt").read_text(encoding="utf-8").splitlines()
                         if not l.startswith("#"))
        runs = [r for r in re.split(r"\[[^\]]*\]", text) if r.split()]
        mech.append((t, [[(g, k.get(g)) for g in re.findall("[a-z]", r.lower())] for r in runs]))
        s = (HERE / f"reading_{t}.md").read_text(encoding="utf-8").split("\n\n", 2)[2]
        read[t] = " ".join(a or "[%s]" % b.strip("[]{}⟨⟩") for a, b in
                           re.findall("⟦([^⟧]*)⟧|([{⟨][^}⟩]*[}⟩]|\\[\\.\\.\\])", s))
    return mech, read


_mechanical, _reading = mechanical, reading


def mechanical():
    return list(_mechanical()) + _added()[0]


def reading():
    return {**_reading(), **_added()[1]}
