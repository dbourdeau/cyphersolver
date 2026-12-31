"""Adapter for docs/_replay.py: group-aligned period-4 Vigenere key.tsv (EVOJ) on transcription/bangkok-1877-01-31.txt against reading/bangkok-1877-01-31.md."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/bangkok-1877-01-31.txt",
    "reading": "reading/bangkok-1877-01-31.md",
}

_spec = importlib.util.spec_from_file_location("reynolds1877_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    alph, pos, shifts, _kw = _d.load_key()
    out = []
    for doc_id in _d.DOCS:
        groups = _d.load_groups(doc_id)
        pairs = _d.decrypt_groups(groups, alph, pos, shifts)
        units = []
        for g_idx, (c_grp, p_grp) in enumerate(pairs):
            base = 5 * g_idx
            for j, (c, p) in enumerate(zip(c_grp.lower(), p_grp.lower())):
                if c == "?":
                    units.append((f"{(base + j) % len(shifts)}:?", "?"))
                elif c.isalpha():
                    units.append((f"{(base + j) % len(shifts)}:{c}", p))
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
