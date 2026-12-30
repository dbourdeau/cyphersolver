"""Adapter for docs/_replay.py: key.tsv (OURDESTINYISONE) on transcription/savannah-1863-09-07.txt against reading/savannah-1863-09-07.md.

The entire message body is enciphered (20 cipher words), so the denominator counts strictly the 20 cipher words.
"""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/savannah-1863-09-07.txt",
    "reading": "reading/savannah-1863-09-07.md",
}

_spec = importlib.util.spec_from_file_location("manigault1863_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    key = _d.load_key()
    groups = _d.load_groups()
    dec = _d.vig_decrypt_groups(groups, key, 0)
    words = [x[4] for x in dec]
    return [(_d.DOC_ID, words)]


def reading():
    raw = open(os.path.join(HERE, "reading", f"{_d.DOC_ID}.md"), encoding="utf-8").read()
    m = re.search(r"## Reading\s*\n\n(.+)", raw, re.S)
    body = m.group(1).strip() if m else ""
    return {_d.DOC_ID: body}
