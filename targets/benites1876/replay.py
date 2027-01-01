"""Adapter for docs/_replay.py: benites1876 (Catalogue #13028)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    # key_5882.tsv: n, s, 2 from the clear texts of the telegrams of 11 and 15 October 1876, added on 1 January 2027
    for name in (SOURCES["key"], "key_5882.tsv"):
        for line in open(os.path.join(HERE, name), encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if parts[0].strip() in ("cipher", "sign"):
                continue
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
                toks = [t for t in rest.strip().split() if t]
                out.append((lbl.strip(), [[(t, key.get(t)) for t in toks]]))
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
