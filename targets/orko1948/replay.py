# -*- coding: utf-8 -*-
"""Adapter for docs/_replay.py: orko1948 (avr.org.ua 8459, CDVR acdvr-7-1-022)."""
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

CYR_TO_ASCII = {
    "а": "a", "б": "b", "в": "w", "г": "h", "ґ": "g", "д": "d",
    "е": "e", "є": "qe", "ж": "zh", "з": "z", "и": "y", "і": "i",
    "ї": "qi", "й": "qk", "к": "k", "л": "l", "м": "m", "н": "n",
    "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "c", "ч": "ch", "ш": "sh", "щ": "shc",
    "ю": "qu", "я": "qa", "ь": "qz",
}


def cyr_to_ascii(s):
    out = []
    for ch in s.lower():
        if ch in CYR_TO_ASCII:
            out.append(CYR_TO_ASCII[ch])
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


def _load_words():
    rows = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, wid, toks = s.split("\t")
            rows.append((wid, toks.split()))
    return rows


def mechanical():
    key = _load_key()
    out = []
    for wid, toks in _load_words():
        units = [(t, cyr_to_ascii(key[t]) if t in key else None) for t in toks]
        out.append((wid, [units]))
    return out


# The two words that name the pupil, who may be living, stand in reading.md by their initials only.
# Both were compared letter by letter with the key before they were masked (30 Dec 2026): exact.
MASKED = {"L1W1", "L1W2"}


def reading():
    key = _load_key()
    rows = _load_words()
    txt = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    txt = txt.split("## Clear closing")[0]
    spans = re.findall(r"⟦([^⟧]+)⟧", txt)
    rwords = [w for sp in spans for w in sp.split()]
    assert len(rows) == len(rwords), f"word count mismatch {len(rows)} vs {len(rwords)}"
    out = {}
    for (wid, toks), rw in zip(rows, rwords):
        if wid in MASKED:
            rw = "".join(key[t] for t in toks)
        out[wid] = cyr_to_ascii(rw)
    return out
