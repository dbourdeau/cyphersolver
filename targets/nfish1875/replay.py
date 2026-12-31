"""Adapter for docs/_replay.py: Quagmire III key.tsv (JASMIN) on transcription/berlin-1875-12-07.txt against reading/berlin-1875-12-07.md."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/berlin-1875-12-07.txt",
    "reading": "reading/berlin-1875-12-07.md",
}

_spec = importlib.util.spec_from_file_location("nfish1875_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    alph, pos, shifts, _kw = _d.load_key()
    out = []
    for doc_id in _d.DOCS:
        groups = _d.load_groups(doc_id)
        pairs = _d.decrypt_groups(groups, alph, pos, shifts)
        units = []
        idx = 0
        for c_grp, p_grp in pairs:
            c_clean = re.sub(r"[^A-Za-z]", "", c_grp).lower()
            for c, p in zip(c_clean, p_grp.lower()):
                units.append((f"{idx % len(shifts)}:{c}", p))
                idx += 1
        out.append((doc_id, [units]))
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
