"""Adapter for docs/_replay.py: crimea1920no10 (Catalogue #11172)."""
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


def extract_all_pairs():
    pairs = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            for g in s.split():
                if len(g) % 2 == 1 and len(g) >= 3:
                    # Preserve odd-length operator slip (7-digit '0060329' = stray leading '0' before '060329')
                    # as an unmapped 3-digit token followed by the remaining 2-digit pairs, without silent correction.
                    pairs.append(g[:3])
                    g = g[3:]
                for i in range(0, len(g), 2):
                    p = g[i : i + 2]
                    if len(p) == 2:
                        pairs.append(p)
    return pairs


def extract_non_null_pairs():
    return [p for p in extract_all_pairs() if p != "00"]


def mechanical():
    key = _load_key()
    units = []
    for p in extract_non_null_pairs():
        if "?" in p or p not in key:
            units.append((p, None))
        else:
            units.append((p, _enc(key[p])))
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
