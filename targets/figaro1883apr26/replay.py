"""Mechanical replay adapter for unspaced numeric target figaro1883apr26 (Catalogue #5794)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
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
            v = parts[1].strip()
            key[parts[0].strip()] = None if v == "?" else v
    return key


def mechanical():
    # The printed lines break inside suis and Suisse, so the three are joined and words are counted once (22 Dec 2026).
    key = _load_key()
    toks = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                rest = line.split(":", 1)[1]
                toks += [t for t in rest.strip().split() if t and t != "/"]
    return [("L01-L03", [[(t, key.get(t)) for t in toks]])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+(?:-L\d+)?)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out
