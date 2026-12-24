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


# Added 24 Dec 2026: BnF Arabe 2728 (paris/), the volume of the Paris part that writes its dots. Arabe 2718 leaves many dots
# out and Arabe 2702 all of them, so there the key does not give one letter per digit; they are compared digit by digit in
# paris/check_2718.py and paris/check_2702.py instead.
def _paris_rows():
    for line in open(os.path.join(HERE, "paris", "words_2728.tsv"), encoding="utf-8").read().splitlines()[1:]:
        yield line.split("\t")


def _paris_mechanical():
    key = {}
    for line in open(os.path.join(HERE, "paris", "key_dots.tsv"), encoding="utf-8").read().splitlines()[1:]:
        c = line.split("\t")
        for dots, letter in enumerate(c[1:]):
            if letter:
                key["%s.%d" % (c[0], dots)] = AR_TO_ASCII[letter]
    return [("2728", [[(None, AR_TO_ASCII[x[1:]]) if x[0] == "'" else (x, key[x]) for x in r[1].split()] for r in _paris_rows()])]


def _paris_reading():
    # "egg" (view 69) is the one entry corrected: the scribe wrote one digit too many. The correction is marked with [ ].
    return {"2728": " ".join("[" + _tr(r[3]) + "]" if r[2] != r[3] else _tr(r[3]) for r in _paris_rows())}


def mechanical():
    key = _load_key()
    units = []
    for line in open(os.path.join(HERE, "transcription_v1.txt"), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        _, toks = line.rstrip("\n").split(": ", 1)
        for t in toks.split():
            units.append((t, key.get(t, None)))
    return [("f1a", [units])] + _paris_mechanical()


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
    return {"f1a": " ".join(words), **_paris_reading()}
