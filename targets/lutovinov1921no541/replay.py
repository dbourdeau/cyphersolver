"""Adapter for docs/_replay.py: lutovinov1921no541 (Catalogue #11249).

Because docs/_replay.py strips non-ASCII characters in fold(), both mechanical() and reading() apply an exact
prefix-free 1-to-1 reversible Latin encoding over {a..z}\{j,v,y} (matching the krassin1921 replay convention)
so every single Cyrillic letter, bracketed emendation, and unread hole is compared strictly character-for-character.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

# Prefix-free bijection from Cyrillic letters to {a..z}\{j,v,y} ('x' used strictly as a 2-char escape prefix)
_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "xz", "з": "z", "и": "i", "й": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "xh", "ц": "xc", "ч": "xk", "ш": "xs", "щ": "xq",
    "ъ": "q", "ы": "xw", "ь": "q", "э": "xe", "ю": "xu", "я": "xa",
}


def _encode_rev(s):
    out = []
    for ch in s:
        low = ch.lower()
        if low in _CYR_TO_LAT:
            out.append(_CYR_TO_LAT[low])
        else:
            out.append(ch)
    return "".join(out)


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if not parts or parts[0].strip() in ("", "pair") or parts[0].startswith("#"):
                continue
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    groups = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            groups.extend(s.split())

    trim_idx = meta["framing"]["trim_leading_digit_group_index"]
    drop_set = set(meta["framing"]["drop_duplicate_burst_group_indices"])
    n = meta["grid_rows"]

    eff_groups = []
    for idx, g in enumerate(groups):
        if idx in drop_set:
            continue
        eff_groups.append(g[1:] if idx == trim_idx else g)

    digits = "".join(eff_groups)[: n * n]
    grid = [[digits[c * n + r] for c in range(n)] for r in range(n)]
    row_str = "".join("".join(row) for row in grid)
    pairs = [row_str[i + 1] + row_str[i] for i in range(0, n * n - 1, 2)]

    units = []
    for p in pairs:
        if p in key:
            units.append((p, _encode_rev(key[p])))
        else:
            units.append((p, None))
    return [("L01", [units])]


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = _encode_rev(m.group(2).strip())
    return out
