"""Mechanical replay adapter for reversed polyphonic target figaro1888aug17 (Catalogue #5598)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {'0': ['k'], '1': ['t', 'u'], '2': ['s', 'v'], '3': ['r', 'w'], '4': ['q', 'x'], '5': ['p', 'y'], '6': ['o', 'z'], '7': ['n'], '8': ['m'], '9': ['l']}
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
                words = []
                for grp in rest.split("/"):
                    toks = [t for t in grp.strip().split() if t]
                    if toks:
                        # Each digit group is read backwards (right-to-left within the group, left-to-right across groups)
                        rev_toks = toks[::-1]
                        words.append([(t, key.get(t)) for t in rev_toks])
                out.append((lbl.strip(), words))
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
