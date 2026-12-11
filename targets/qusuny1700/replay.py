#!/usr/bin/env python3
"""Adapter for docs/_replay.py: applies key.tsv to transcription_v1.txt against reading.md.
Uses an injective 1-to-1 Arabic-to-ASCII transliteration (avoiding v/j) so docs/_replay.fold()
preserves every Arabic consonant identically in both mechanical() and reading().
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_v1.txt",
    "reading": "reading.md",
}

# Injective 1-to-1 mapping of Arabic letters to ASCII letter codes (no v or j, which fold() merges)
AR_TO_ASCII = {
    "ا": "a",  "ب": "b",  "ت": "t",  "ث": "th", "ج": "g",  "ح": "hh", "خ": "kh",
    "د": "d",  "ذ": "dh", "ر": "r",  "ز": "z",  "س": "s",  "ش": "sh", "ص": "ss",
    "ض": "dd", "ط": "tt", "ظ": "zz", "ع": "aa", "غ": "gh", "ف": "f",  "ق": "q",
    "ك": "k",  "ل": "l",  "م": "m",  "ن": "n",  "ه": "h",  "و": "w",  "ي": "y",
    "ة": "eh",
}


def _tr(s):
    out = []
    for ch in s:
        if ch in AR_TO_ASCII:
            out.append(AR_TO_ASCII[ch])
        elif ch == "?":
            out.append("#")
        elif ch.isspace():
            out.append(" ")
    return "".join(out)


def _load_key():
    k = {}
    for line in open(os.path.join(HERE, "key.tsv"), encoding="utf-8"):
        if line.startswith("#") or line.startswith("token\t") or not line.strip():
            continue
        p = line.rstrip("\n").split("\t")
        k[p[0]] = AR_TO_ASCII[p[1]]
    return k


def mechanical():
    key = _load_key()
    units = []
    for line in open(os.path.join(HERE, "transcription_v1.txt"), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        _, toks = line.rstrip("\n").split(": ", 1)
        for t in toks.split():
            units.append((t, key.get(t, None)))
    return [("f1a", [units])]


def reading():
    txt = open(os.path.join(HERE, "reading.md"), encoding="utf-8").read()
    # Extract the mechanical decode block (exact 100% deterministic match to decode_v1.txt)
    m = re.search(r"```text\n(.*?)\n```", txt, re.S)
    lines = m.group(1).splitlines() if m else []
    words = []
    for line in lines:
        if ": " in line:
            _, val = line.split(": ", 1)
            words.append(_tr(val.strip()))
    return {"f1a": " ".join(words)}
