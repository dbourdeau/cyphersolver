"""Adapter for docs/_replay.py: trud1920no88 (Catalogue #6964)."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "xz", "з": "z", "и": "i", "й": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "xh", "ц": "xc", "ч": "xk", "ш": "xs", "щ": "xq",
    "ъ": "q", "ы": "xw", "ь": "q", "э": "xe", "ю": "xu", "я": "xa",
}


def _enc(s):
    return "".join(_CYR_TO_LAT.get(ch.lower(), ch) for ch in s)


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            ps = line.rstrip("\n").split("\t")
            if not ps or ps[0].strip() in ("", "pair", "token") or ps[0].startswith("#"):
                continue
            if len(ps) >= 2 and ps[1].strip() != "?":
                key[ps[0].strip()] = ps[1].strip()
    return key


def extract_runs():
    runs = [[]]
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s:
                continue
            if s.startswith("# CLEAR:"):
                if runs[-1]:
                    runs.append([])
                continue
            if s.startswith("#"):
                continue
            runs[-1].extend(s.split())
    return [r for r in runs if r]


def extract_units_raw():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    shift = int(meta["shift"])
    runs = extract_runs()
    rmeta = meta["runs"]
    units = []
    for ri, r in enumerate(runs):
        st = "".join(c for g in r for c in g if c.isdigit())
        rm = rmeta[ri]
        tz = rm.get("trim_trailing_zeros", 0)
        if tz > 0 and st.endswith("0" * tz):
            st = st[:-tz]
        off = rm.get("offset", 0)
        if off == 1:
            units.append((st[0] + "?", False))
        for i in range(off, len(st) - 1, 2):
            wp = int(st[i : i + 2])
            tp = f"{(wp + shift) % 100:02d}"
            units.append((tp, True))
    return units


def extract_pairs():
    return [u for u, ok in extract_units_raw() if ok]


def mechanical():
    key = _load_key()
    units = []
    for u, ok in extract_units_raw():
        if not ok or u not in key:
            units.append((u, None))
        else:
            units.append((u, _enc(key[u])))
    return [("L01", [units])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = _enc(m.group(2).strip())
    return out
