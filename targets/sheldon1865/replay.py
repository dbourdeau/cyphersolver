"""Adapter for docs/_replay.py: Union Cipher Book No. 1 (key.tsv) on transcription/*.txt against reading/*.md."""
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

_spec = importlib.util.spec_from_file_location("sheldon1865_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

NUM_WORDS = {
    "10:30 a.m.": "ten thirty a.m.",
    "12": "twelve",
    "6": "six",
    "1:00 a.m.": "one a.m.",
    "7": "seven",
    "4:30 p.m.": "four thirty p.m.",
    "10": "ten",
}


def mechanical():
    cw = _d.load_codewords()
    out = []
    for doc_id in _d.DOCS:
        res = _d.decode_doc(doc_id, cw)
        words = []
        for raw, val, is_code in res["decoded"]:
            if is_code and val in ("Period", "Signature"):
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
        out[doc_id] = " ".join(l.strip() for l in m.group(1).splitlines() if l.strip() and not l.strip().startswith("#")) if m else ""
    return out
