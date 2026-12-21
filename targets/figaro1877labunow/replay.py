"""Adapter for docs/_replay.py: figaro1877labunow (Catalogue #5624)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                words = [w.strip() for w in rest.strip().split("  ") if w.strip()]
                grouped = [[(t, key.get(t)) for t in w.split() if t] for w in words]
                out.append((lbl.strip(), grouped))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out
