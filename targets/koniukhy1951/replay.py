# -*- coding: utf-8 -*-
"""Adapter for docs/_replay.py: koniukhy1951 (HDA SBU f. 13, spr. 372, t. 26, ff. 154-156; avr.org.ua 22227).

Applies the homophonic line/character fraction key (key.tsv) to all 50 lines of
transcription.txt that contain unredacted fraction tokens (excluding redacted
'[name: N signs]' groups, clear punctuation, and +748-shifted numerals, which are
verified separately in decode.py and control.py), comparing against the 50 ⟦...⟧
spans in reading.md.
"""
import os
import re

from decode import MASKED_VILLAGES

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

# The village names are masked in reading.md. Each was compared sign by sign with the key before it was masked (31 Dec 2026):
# all exact but two clerk's slips and one open sign, which are kept as such. In the comparison every sign of a masked word stands
# as "m", and a slip as "[x]" in the reading, so that replay.tsv does not print the names and the counts stay the same.
PLACEHOLDER = re.compile(r"\(закрито(?:\[\.\.\.\])?\)")

REDACT_RE = re.compile(r"^\[name:\s*\d+\s+signs\]$")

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


def _load_segments():
    segs = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, fol, eref, raw = s.split("\t")
            toks = []
            for gi, grp in enumerate(raw.split("|")):
                g = grp.strip()
                if REDACT_RE.match(g):
                    continue
                slips = MASKED_VILLAGES.get(sid, {}).get(gi)
                for ti, t in enumerate(g.split()):
                    if not t.startswith("#") and not t.startswith("@"):
                        toks.append((t, None if slips is None else (gi, ti in slips)))
            if toks:
                segs.append((sid, toks))
            elif any(g.strip().startswith("#") for g in raw.split("|")):
                # Numeric-only lines (F154_E5_L9, F155_E6_L7) still have ⟦...⟧ spans
                segs.append((sid, []))
    return segs


def _load_reading_spans():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        txt = fh.read()
    txt = txt.split("## Notes")[0]
    return re.findall(r"⟦([^⟧]+)⟧", txt)


def mechanical():
    key = _load_key()
    out = []
    for sid, toks in _load_segments():
        units = []
        for t, masked in toks:
            v = key.get(t)
            if masked:
                units.append(("masked", None if v is None else "m"))
            elif v is None:
                units.append((t, None))
            else:
                enc = cyr_to_ascii(v)
                if enc:
                    units.append((t, enc))
        out.append((sid, [units]))
    return out


def reading():
    segs = _load_segments()
    r_spans = _load_reading_spans()
    assert len(segs) == len(r_spans), f"span count mismatch {len(segs)} vs {len(r_spans)}"
    key = _load_key()
    out = {}
    for (sid, toks), rtxt in zip(segs, r_spans):
        fill = {}
        for t, masked in toks:
            if masked:
                gi, slip = masked
                fill.setdefault(gi, []).append("[...]" if key.get(t) is None else "[x]" if slip else "m")
        parts = PLACEHOLDER.split(rtxt)
        assert len(parts) == len(fill) + 1, f"{sid}: masked words in reading.md and decode.py differ"
        text = cyr_to_ascii(parts[0])
        for gi, part in zip(sorted(fill), parts[1:]):
            text += "".join(fill[gi]) + cyr_to_ascii(part)
        out[sid] = text
    return out
