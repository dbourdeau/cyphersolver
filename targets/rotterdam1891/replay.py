"""Adapter for docs/_replay.py: key.tsv (dotted A=1..Z=26, 25=y=ij) on rotterdam1891.
DIVIDED = False because the literal print contains three compositor word-boundary quirks
(knophaar merged, groots te split, blaadje/s wrapped without hyphen) while all numeric
tokens align continuously against the 85 words of reading.md.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    return dict(l.split("\t")[:2] for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def mechanical():
    key = _load_key()
    out = []
    doc_id = None
    units = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if ln.startswith("@ "):
            if doc_id is not None:
                out.append((doc_id, [units]))
            doc_id = ln[2:].strip()
            units = []
        elif doc_id and ln.strip() and not ln.startswith("#"):
            cleaned = re.sub(r"\{[^}]*\}", "", ln)
            for num in re.findall(r"\d+", cleaned):
                units.append((num, key[num]))
    if doc_id is not None:
        out.append((doc_id, [units]))
    return out


def reading():
    out = {}
    doc_id = None
    lines = []
    for ln in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            if doc_id is not None:
                out[doc_id] = " ".join(lines)
            doc_id = ln[3:].strip()
            lines = []
        elif doc_id and ln.strip() and not ln.startswith("#"):
            lines.append(ln.strip())
    if doc_id is not None:
        out[doc_id] = " ".join(lines)
    return out
