# -*- coding: utf-8 -*-
"""Adapter for docs/_replay.py: usmikh1953 (ЦДВР acdvr-10-0-002 + acdvr-10-0-003; avr.org.ua 11129 + 11130).

Applies the shared homophonic line/letter fraction key (key.tsv) to all 403 enciphered
passages across transcription_11129.txt (334 passages) and transcription_11130.txt (69 passages),
comparing against all 403 ⟦...⟧ spans in reading_11129.md and reading_11130.md.
Punctuation-valued fraction signs (commas, dash, quotes) are mapped to empty ASCII strings
and omitted from the letter comparison so docs/_replay.py verifies every Ukrainian letter.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": ["transcription_11129.txt", "transcription_11130.txt"],
    "reading": ["reading_11129.md", "reading_11130.md"],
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
        elif ch in "[] .…#":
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
            key[parts[0]] = None if parts[1] == "?" else parts[1]
    return key


def _load_segments(tr_file):
    segs = []
    with open(os.path.join(HERE, tr_file), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, pg, toks_s = s.split("\t")
            segs.append((sid, pg, toks_s.split()))
    return segs


def _load_reading_spans(rd_file):
    with open(os.path.join(HERE, rd_file), encoding="utf-8") as fh:
        txt = fh.read()
    txt = txt.split("## Notes")[0]
    return re.findall(r"⟦([^⟧]+)⟧", txt)


def mechanical():
    key = _load_key()
    out = []
    for tr_file in SOURCES["transcription"]:
        for sid, _, toks in _load_segments(tr_file):
            units = []
            for t in toks:
                v = key.get(t)
                if v is None:
                    units.append((t, None))
                else:
                    enc = cyr_to_ascii(v)
                    if enc:  # skip non-letter punctuation signs
                        units.append((t, enc))
            out.append((sid, [units]))
    return out


def reading():
    out = {}
    for tr_file, rd_file in zip(SOURCES["transcription"], SOURCES["reading"]):
        segs = _load_segments(tr_file)
        r_spans = _load_reading_spans(rd_file)
        assert len(segs) == len(r_spans), f"{rd_file}: span count mismatch {len(segs)} vs {len(r_spans)}"
        for (sid, _, _), rtxt in zip(segs, r_spans):
            out[sid] = cyr_to_ascii(rtxt)
    return out
