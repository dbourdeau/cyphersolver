"""Adapter for docs/_replay.py: zero-polyphony 38-sign key.tsv applied to transcription_human.txt,
compared against reading.md (Round-32 scholarly edition, cipher words inside ⟦...⟧).
"""
from __future__ import annotations

import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY: dict[str, list[str]] = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_human.txt",
    "reading": "reading.md",
}
PUNCT = {".", ",", ":", ";", "!", "?", "[torn]", "[blot]", "[symbol]"}


def _is_cipher_tok(tok: str) -> bool:
    if tok in ("|",) or tok in PUNCT:
        return False
    if (tok.startswith("{") and tok.endswith("}")) or (tok.startswith("[") and tok.endswith("]")):
        return False
    return True


def mechanical():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for ln in fh.read().splitlines()[1:]:
            if ln.strip():
                c, v, _st, _cnt = ln.split("\t")
                key[c] = None if v == "?" else v
    out = []
    with open(os.path.join(HERE, "transcription_human.txt"), encoding="utf-8") as fh:
        for ln in fh.read().splitlines():
            s = ln.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split()
            lid = parts[0]
            words = []
            cur = []
            for t in parts[1:]:
                if _is_cipher_tok(t):
                    c = t.lower()
                    cur.append((c, key[c]))
                else:
                    if cur:
                        words.append(cur)
                        cur = []
            if cur:
                words.append(cur)
            out.append((lid, words))
    return out


def reading():
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        text = fh.read()
    m = re.search(r"^## Reading\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    assert m, "Missing ## Reading section in reading.md"
    out = {}
    for ln in m.group(1).splitlines():
        lm = re.match(r"^- \*\*([A-Z]\d+):\*\*\s*(.*)$", ln.strip())
        if not lm:
            continue
        lid, body = lm.group(1), lm.group(2)
        items = re.findall(r"⟦([^⟧]+)⟧", body)
        out[lid] = " ".join(items)
    return out
