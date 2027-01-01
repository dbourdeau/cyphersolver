"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import importlib.util, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_spec = importlib.util.spec_from_file_location("dockray1876_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    fwd = _d.load_key()
    out = []
    for doc_id, clines in _d.load_docs():
        words = []
        for cw in _d.cipher_words_of(clines):
            units = [(ch.lower(), fwd[ch.lower()]) for ch in cw]
            words.append(units)
        out.append((doc_id, words))
    return out


CLEAR_WORDS = {"vermont", "timothy", "cooper", "john"}


def reading():
    raw = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"^##\s+(\S+)\s*\n\n([^\n]+)", raw, re.M):
        toks = [w for w in m.group(2).strip().split() if re.sub(r"[^A-Za-z]", "", w).lower() not in CLEAR_WORDS]
        out[m.group(1).strip()] = " ".join(toks)
    return out
