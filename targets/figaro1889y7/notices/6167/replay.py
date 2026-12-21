"""Mechanical replay adapter for figaro1889nov08y7 (Catalogue #6167)."""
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
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                if DIVIDED:
                    words = []
                    for grp in rest.split(" / "):
                        toks = [t for t in grp.strip().split() if t]
                        if toks:
                            words.append([(t, key.get(t)) for t in toks])
                    out.append((lbl.strip(), words))
                else:
                    toks = [t for t in rest.strip().split() if t and t != "/"]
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
