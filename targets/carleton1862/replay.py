"""Adapter for docs/_replay.py: Caesar (-1) key.tsv on transcription.txt against reading.md."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("carleton1862_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    key = _d.load_key()
    out = []
    for idx, (_, cwords, _) in enumerate(_d.decode_all(), 1):
        words = []
        for cw in cwords:
            units = [(ch.lower(), key[ch.lower()]) for ch in cw if ch.isalpha()]
            if units:
                words.append(units)
        out.append((f"passage-{idx}", words))
    return out


def reading():
    raw = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    m1 = re.search(r"## Passage 1[^\n]*\n\n([^\n]+)", raw)
    m2 = re.search(r"## Passage 2[^\n]*\n\n(.*)$", raw, re.S)
    p1 = m1.group(1).strip() if m1 else ""
    p2 = " ".join(l.strip() for l in m2.group(1).splitlines() if l.strip() and not l.strip().startswith("#")) if m2 else ""
    return {"passage-1": p1, "passage-2": p2}
