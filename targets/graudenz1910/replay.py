"""Adapter for docs/_replay.py: Graudenz 1910 German Continental Morse Soldatenkarte (Catalogue #7206)."""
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
            code, val = line.split("\t", 1)
            key[code.strip()] = val.strip()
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
                words = []
                for g in rest.split("/"):
                    toks = g.strip().split()
                    words.append([(t, None if t == "?" else key.get(t)) for t in toks])
                out.append((lbl.strip(), words))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@([RM]\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out
