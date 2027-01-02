"""Adapter for docs/_replay.py: key.tsv on transcription_<id>.txt against reading_<id>.md.

A unit is a code word. Where the code book prints alternatives (Company(ies), his (their)), the value compared is the
printed alternative that the reading uses; decode.py --check refuses a form that the book does not allow."""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_<id>.txt", "reading": "reading_<id>.md"}

_spec = importlib.util.spec_from_file_location("bostwick1897_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mechanical():
    return [(doc, [[(c, v)] for c, v, _ in _d.pairs(doc)]) for doc in _d.DOCS]


def reading():
    return {doc: " ".join(_d.spans(doc)) for doc in _d.DOCS}
