"""Adapter for docs/_replay.py: mechanical route transposition + crib-proven codebook (decode.py) against reading/*.md."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key_routes.tsv",
    "transcription": "transcription/",
    "reading": "reading/",
}

_spec = importlib.util.spec_from_file_location("wardept1872_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    routes, codewords = _d.load_key()
    out = []
    for doc_id in _d.DOCS:
        res = _d.decode_doc(doc_id, routes, codewords)
        open_pos = _d.OPEN_POSITIONS[doc_id]
        words = []
        for i, w in enumerate(res["msg"]):
            if i in open_pos:
                words.append([(w, None)])
            elif w.lower() in codewords:
                val = codewords[w.lower()]
                words.append([(w, "" if val == "." else val)])
            else:
                words.append([(w, w)])
        for w in res["fillers"]:
            words.append([(w, "")])
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in _d.DOCS:
        raw = open(os.path.join(HERE, "reading", f"{doc_id}.md"), encoding="utf-8").read()
        m = re.search(r"## Reading\n\n(.*?)(?:\n\n## |\Z)", raw, re.S)
        body = m.group(1) if m else ""
        body = " ".join(
            l.strip() for l in body.splitlines() if l.strip() and not l.strip().startswith("#")
        )
        out[doc_id] = re.sub(r"\[[A-Za-z]+\]", "[...]", body)
    return out
