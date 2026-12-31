"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("cam1876sc_add_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    fwd, inv = _d.load_key()
    out = []
    for doc_id, direction, clines in _d.load_docs():
        tbl = fwd if direction == "forward" else inv
        pfx = "" if direction == "forward" else "inv:"
        joined = " ".join(clines).replace("= ", "").replace("-", " ")
        words = []
        for cw in joined.split():
            units = [(pfx + ch.lower(), tbl[ch.lower()]) for ch in cw if ch.isalpha()]
            if units:
                words.append(units)
        out.append((doc_id, words))
    return out


def reading():
    raw = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"^##\s+(\S+)\s*\n\n([^\n]+)", raw, re.M):
        out[m.group(1).strip()] = m.group(2).strip()
    return out
