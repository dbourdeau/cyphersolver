"""Adapter for docs/_replay.py: the key on transcription_<id>.txt against reading_<id>.md.

A word that is not read at all ([..]) and a code word without a value ([D^e], [<orum>]) go in as one open unit,
so that their signs are not matched with the words beside them.
"""
import importlib.util
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_<id>.txt", "reading": "reading_<id>.md"}

_spec = importlib.util.spec_from_file_location("r5430_decode", os.path.join(HERE, "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


CODE = re.compile(r"\[(\.\.|<\w+>|[A-Z](\^\w)?)\][.,;:»]*$")


def mechanical():
    return [(d, [[("".join(t for t, _ in u), None)] if CODE.match(w) else u for u, _, w in _d.pairs(d)]) for d in _d.DOCS]


def reading():
    return {d: " ".join("[..]" if CODE.match(w) else w for w in _d.reading_words(d)) for d in _d.DOCS}
