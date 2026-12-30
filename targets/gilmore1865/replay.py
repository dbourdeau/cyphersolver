"""Adapter for docs/_replay.py: Union Cipher Book No. 2 (key.tsv) on transcription/362-0964.txt against reading/362-0964.md."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/",
    "reading": "reading/",
}

_spec = importlib.util.spec_from_file_location("gilmore1865_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

NUM_WORDS = {
    "1. P.M.": "one p.m.",
    "16": "sixteen",
}

# Trailing filler cells after the signature (R8 C7 'govia', R8 C8 'ot') and cancelled R7 C1 slot
SKIP_RAW = {"[cancelled]", "govia", "ot"}


def mechanical():
    cw = _d.load_codewords()
    out = []
    for doc_id in _d.DOCS:
        res = _d.decode_doc(doc_id, cw)
        words = []
        for raw, val, is_code in res["decoded"]:
            if raw in SKIP_RAW:
                continue
            if is_code and val == "Period":
                continue
            v = NUM_WORDS.get(val, val)
            parts = [p for p in v.split() if any(ch.isalpha() for ch in p)]
            if not parts:
                continue
            words.append([(raw, " ".join(parts))])
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in _d.DOCS:
        raw = open(os.path.join(HERE, "reading", f"{doc_id}.md"), encoding="utf-8").read()
        m = re.search(r"## Reading\n\n(.*)$", raw, re.S)
        out[doc_id] = " ".join(
            l.strip() for l in m.group(1).splitlines()
            if l.strip() and not l.strip().startswith("#")
        ) if m else ""
    return out
