"""Adapter for docs/_replay.py: key.tsv on transcription/charleston-1862-12-10.txt against reading/charleston-1862-12-10.md.

The transcription contains strictly the 14 cipher words (75 letters), so the replay denominator
counts only cipher words (clear opening prose is excluded from both sides).
"""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/charleston-1862-12-10.txt",
    "reading": "reading/charleston-1862-12-10.md",
}

_spec = importlib.util.spec_from_file_location("beauregard1862_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    mp = _d.load_key()
    groups = _d.load_groups()
    dec = _d.decrypt_groups(groups, mp)
    words = [pairs for _, _, pairs in dec]
    return [(_d.DOC_ID, words)]


def reading():
    raw = open(os.path.join(HERE, "reading", f"{_d.DOC_ID}.md"), encoding="utf-8").read()
    m = re.search(r"## Reading\s*\n\n(.+)", raw, re.S)
    body = m.group(1).strip() if m else ""
    return {_d.DOC_ID: body}
