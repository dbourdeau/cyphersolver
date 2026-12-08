"""Adapter for docs/_replay.py: key.tsv applied to transcription_human.txt against reading.md (Catalogue #2647)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_human.txt", "reading": "reading.md"}

OTTOMAN_TO_ASCII = {
    "ا": "al", "ب": "ba", "پ": "pa", "ت": "ta", "ث": "th",
    "ج": "ji", "چ": "ch", "ح": "ha", "خ": "kh", "د": "da",
    "ذ": "dh", "ر": "ra", "ز": "za", "ژ": "zh", "س": "si",
    "ش": "sh", "ص": "sa", "ض": "dd", "ط": "tt", "ظ": "zz",
    "ع": "ay", "غ": "gh", "ف": "fa", "ق": "qa", "ك": "ka",
    "گ": "ga", "ڭ": "ng", "ل": "la", "م": "mi", "ن": "nu",
    "و": "wa", "ه": "he", "ي": "ya", "ء": "hm",
}


def _to_ascii(s):
    out = []
    for ch in s:
        if ch == "#":
            out.append("#")
        elif ch in OTTOMAN_TO_ASCII:
            out.append(OTTOMAN_TO_ASCII[ch])
    return "".join(out)


def _is_cipher(tok):
    return (tok.startswith("E1_") or tok.startswith("E2_")) and len(tok) == 8 and tok[3:].isdigit()


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            p = line.split("\t")
            if p[4] == "anchored" and p[2] != "?":
                key[p[0]] = p[2]
    return key


def mechanical():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            lid, rest = line.split(" ", 1)
            units = []
            for m in re.finditer(r"\{([^}]+)\}|(\S+)", rest):
                if m.group(1) is not None:
                    asc = _to_ascii(m.group(1))
                    if asc:
                        units.append((None, asc))
                else:
                    tok = m.group(2)
                    if _is_cipher(tok):
                        units.append((tok, key.get(tok)))
                    else:
                        asc = _to_ascii(tok)
                        if asc:
                            units.append((None, asc))
            out.append((lid, [units]))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith("- **HPBK_"):
                continue
            m = re.match(r"^- \*\*([^:]+):\*\*\s*(.*)$", line)
            if not m:
                continue
            lid, rest = m.group(1), m.group(2)
            rest = re.sub(r"\[\?[^\]]+\]", "#", rest)
            rest = rest.replace("⟦", "").replace("⟧", "")
            words = []
            for tok in rest.split():
                asc = _to_ascii(tok)
                if asc:
                    words.append(asc)
            out[lid] = " ".join(words)
    return out
