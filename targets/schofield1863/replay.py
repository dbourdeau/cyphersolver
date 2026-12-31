"""Adapter for docs/_replay.py: schofield1863 5-column Africa route + local codewords on transcription/657753670.txt against reading/657753670.md."""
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

_spec = importlib.util.spec_from_file_location("schofield1863_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    cw = _d.load_codewords()
    res = _d.decode_doc("657753670", cw)
    words = []
    # Emit the 2 R1 pre-message boundary words as null tokens (zero plaintext output)
    for _, raw in res["r1_boundary"]:
        words.append([(raw, "")])
    for raw, val, kind in res["decoded"]:
        # Keep verbatim ink on clerk slips so replay flags normalized slips explicitly as 'marked'
        out_val = val if kind == "code" else raw
        parts = [p for p in out_val.split() if any(ch.isalpha() for ch in p)]
        if not parts:
            continue
        words.append([(raw, " ".join(parts))])
    # Emit the 5 R14 bottom check words as null tokens so replay denominator equals all 69 body words
    for _, _, raw in res["bottom_blinds"]:
        words.append([(raw, "")])
    return [("657753670", words)]


def reading():
    raw = open(os.path.join(HERE, "reading", "657753670.md"), encoding="utf-8").read()
    m = re.search(r"## Reading\n\n(.*)$", raw, re.S)
    txt = " ".join(l.strip() for l in m.group(1).splitlines() if l.strip() and not l.strip().startswith("#")) if m else ""
    return {"657753670": txt}
