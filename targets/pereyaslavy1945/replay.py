# -*- coding: utf-8 -*-
"""Adapter for docs/_replay.py: pereyaslavy1945.

Applies the period-7 date key [1, 2, 8, 1, 9, 4, 5] (12.8.1945) from key.tsv
over the 33-letter Ukrainian alphabet (Nov 1945 - Feb 1946) and 32-letter
alphabet without ґ (Mar - Apr 1946), and compares against reading.md.
The four disguised numbers in doc 28248 (S15, S17, S18, S19) are emitted with
value None (open / no-value in the established letter key), because stripping
two leading and three trailing digits is presented as a proposal only.
The single ambiguous margin glyph '?' in S29 is likewise emitted with value None.
Both mechanical() and reading() apply the same 1-to-1 Cyrillic and digit -> ASCII
encoding because docs/_replay.py folds ASCII letters only.
"""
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

# Words that carry the name of a private person stand in reading.md by initials only. Each was compared letter by letter
# with the key before it was masked (31 Dec 2026). None: every letter agreed; in the other two a "*" is one letter that
# agreed and is taken from the key output, and the bracketed slip stands as it was.
MASKED = {
    "S07": None, "S08": None, "S31": None, "S36": None, "S41": None, "S42": "*[в]**", "S44": None, "S45": None,
    "S47": None, "S48": None, "S50": "****[р]*", "S51": None,
}
MASKED_NAMES = tuple(MASKED) + ("S01", "S02", "S30", "S35", "S38", "S39")      # and the unread name words

CYR_TO_ASCII = {
    "а": "a", "б": "b", "в": "w", "г": "h", "ґ": "g", "д": "d",
    "е": "e", "є": "qe", "ж": "zh", "з": "z", "и": "y", "і": "i",
    "ї": "qi", "й": "qk", "к": "k", "л": "l", "м": "m", "н": "n",
    "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "c", "ч": "ch", "ш": "sh", "щ": "shc",
    "ю": "qu", "я": "qa", "ь": "qz",
}

DIG_TO_ASCII = {
    "0": "za", "1": "zb", "2": "zc", "3": "zd", "4": "ze",
    "5": "zf", "6": "zg", "7": "zh", "8": "zi", "9": "zj",
}


def encode_ascii(s):
    out = []
    for ch in s.lower():
        if ch in CYR_TO_ASCII:
            out.append(CYR_TO_ASCII[ch])
        elif ch in DIG_TO_ASCII:
            out.append(DIG_TO_ASCII[ch])
        elif ch in "[].…":
            out.append(ch)
    return "".join(out)


def _load_key():
    shifts = []
    alph33 = None
    alph32 = None
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("pos_mod_7\t"):
                continue
            parts = s.split("\t")
            shifts.append(int(parts[2]))
            alph33 = parts[4]
            alph32 = parts[5]
    return shifts, alph33, alph32


def _load_spans():
    spans = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, loc, off, mode, ct = s.split("\t")
            spans.append((sid, loc, int(off), mode, ct))
    return spans


def _load_reading_spans():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        txt = fh.read()
    txt = txt.split("## Notes")[0]
    return re.findall(r"⟦([^⟧]+)⟧", txt)


def mechanical():
    shifts, alph33, alph32 = _load_key()
    spans = _load_spans()
    out = []
    for sid, _, off, mode, ct in spans:
        if mode == "num":
            # Disguised numbers are a proposal, not part of the established letter key
            out.append((sid, [[(ct, None)]]))
        else:
            alph = alph33 if mode == "33" else alph32
            n = len(alph)
            units = []
            for i, ch in enumerate(ct.lower()):
                k = shifts[(i + off) % len(shifts)]
                if ch == "?":
                    units.append((f"?@{k}", None))
                else:
                    pt = alph[(alph.index(ch) - k) % n]
                    units.append((f"{ch}@{k}", encode_ascii(pt)))
            out.append((sid, [units]))
    return out


def reading():
    spans = _load_spans()
    r_spans = _load_reading_spans()
    assert len(spans) == len(r_spans), f"Span count mismatch: {len(spans)} vs {len(r_spans)}"
    out = {}
    key_out = {sid: [v for _, v in words[0]] for sid, words in mechanical()}
    for (sid, _, _, _, _), rtxt in zip(spans, r_spans):
        if sid in MASKED:
            vals = key_out[sid]
            i, parts = 0, []
            for c in MASKED[sid] or "*" * len(vals):
                if c == "*":
                    parts.append(vals[i])
                    i += 1
                else:
                    parts.append(encode_ascii(c))
                    i += c not in "[]"
            out[sid] = "".join(parts)
            continue
        out[sid] = encode_ascii(rtxt)
    return out
