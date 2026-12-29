"""Adapter for docs/_replay.py: sambir_prop_1948 (Catalogue #13064).

Applies the homophonic line/letter fraction key (key.tsv) to both ciphered passages
(P1: ff. 23-25; P2: ff. 36-37) of avr.org.ua record 11512 and compares against reading.md.
Both mechanical() and reading() apply the same deterministic 1-to-1 Cyrillic -> ASCII
transliteration so docs/_replay.py verifies every Ukrainian letter 1-to-1.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {"3/1": ["sc"]}  # 3/1 represents both ш (sh) and щ (sc)
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

CYR_TO_ASCII = {
    "а": "a", "б": "b", "в": "w", "г": "g", "д": "d", "е": "e", "є": "qe",
    "ж": "zh", "з": "z", "и": "y", "і": "i", "ї": "qi", "й": "qj", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s",
    "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "c", "ч": "ch", "ш": "sh",
    "щ": "sc", "ю": "qu", "я": "qa", "ь": "x",
}

def cyr_to_ascii(s):
    out = []
    for ch in s.lower():
        if ch in CYR_TO_ASCII:
            out.append(CYR_TO_ASCII[ch])
        elif ch in "[] .#":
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
            sign, val = parts[0], parts[1]
            key[sign] = None if val == "?" else val
    return key

def _load_passages():
    passages = {}
    cur = None
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("=== PASSAGE "):
                cur = s.split()[2]
                passages[cur] = []
                continue
            if cur and "\t" in s:
                _, rest = s.split("\t", 1)
                passages[cur].extend(rest.split())
    return passages

def mechanical():
    key = _load_key()
    passages = _load_passages()
    out = []
    for pid, toks in passages.items():
        units = []
        for t in toks:
            if "/" not in t:
                # Clear two-digit year (47, 48)
                continue
            val = key.get(t)
            units.append((t, None if val is None else cyr_to_ascii(val)))
        out.append((pid, [units]))
    return out

def reading():
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        text = fh.read()
    out = {}
    for pid in ("P1", "P2"):
        m = re.search(rf"<!-- replay:{re.escape(pid)} -->(.*?)<!-- /replay:{re.escape(pid)} -->", text, re.S)
        assert m, f"Missing replay block for {pid}"
        out[pid] = cyr_to_ascii(m.group(1).strip())
    return out
