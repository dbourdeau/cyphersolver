#!/usr/bin/env python3
"""Key replay adapter for dorotheum1903 (#7159) used by docs/_replay.py."""

import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def _load_key():
    key = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            c, v = ln.split("\t")[:2]
            key[c.strip()] = v.strip()
    return key


def mechanical():
    key = _load_key()
    words = []
    cur = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s:
            continue
        if s.startswith("# MARGIN"):
            if cur:
                words.append(cur)
                cur = []
            continue
        if s.startswith("#"):
            continue
        s = re.sub(r"\{[^}]*\}", " ", s)
        for tok in s.split():
            if tok == "-":
                if cur:
                    words.append(cur)
                    cur = []
            else:
                cur.append((tok, key.get(tok)))
    if cur:
        words.append(cur)
    return [("recto", words)]


def reading():
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦(.*?)⟧", txt, flags=re.S)
    return {"recto": " ".join(s.strip() for s in spans)}
