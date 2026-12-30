# -*- coding: utf-8 -*-
"""Adapter for docs/_replay.py: mineja1650 (Biblioteka Narodowa Rps 12150 III, f. 134v)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

CS_TO_ASCII = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "ж": "zh",
    "з": "z", "и": "i", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
    "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ꙋ": "u", "ф": "f",
    "х": "x", "ц": "c", "ч": "ch", "ш": "sh", "щ": "shc", "ъ": "q", "ь": "j",
    "ѧ": "qa",
}


def to_ascii(s):
    out = []
    for ch in s.lower():
        if ch in CS_TO_ASCII:
            out.append(CS_TO_ASCII[ch])
        elif ch in " []":
            out.append(ch)
    return "".join(out)


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            parts = s.split("\t")
            key[parts[0]] = parts[1]
    return key


def _load_lines():
    rows = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, _, ct = s.split("\t")
            rows.append((lid, ct.split()))
    return rows


def mechanical():
    key = _load_key()
    out = []
    for lid, words in _load_lines():
        wlist = []
        for w in words:
            units = []
            for ch in w:
                low = ch.lower()
                val = key.get(low)
                units.append((low, to_ascii(val) if val else None))
            wlist.append(units)
        out.append((lid, wlist))
    return out


def reading():
    lines = _load_lines()
    txt = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    txt = txt.split("## Clear text")[0]
    spans = re.findall(r"⟦([^⟧]+)⟧", txt)
    assert len(lines) == len(spans), f"span mismatch {len(lines)} vs {len(spans)}"
    return {lid: to_ascii(sp) for (lid, _), sp in zip(lines, spans)}
