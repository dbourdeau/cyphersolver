"""Adapter for docs/_replay.py: key.tsv applied to transcription_human.txt against reading.md (Catalogue #2647)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_human.txt + sheets_550_595_772/transcription_550_595.txt + sheets_550_595_772/transcription_772.txt", "reading": "reading.md + sheets_550_595_772/reading.md"}
SRC = {"transcription": "transcription_human.txt", "reading": "reading.md"}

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


def _mechanical_core():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SRC["transcription"]), encoding="utf-8") as fh:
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


def _reading_core():
    out = {}
    with open(os.path.join(HERE, SRC["reading"]), encoding="utf-8") as fh:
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


def _sheets():
    """The System A sheets 550, 595 and 772 moved here in the round-31 review (sheets_550_595_772/)."""
    import importlib.util
    path = os.path.join(HERE, "sheets_550_595_772", "replay_sheets.py")
    spec = importlib.util.spec_from_file_location("mabeyn1901_sheets", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def mechanical():
    return _mechanical_core() + _sheets().mechanical()


def reading():
    out = _reading_core()
    out.update(_sheets().reading())
    return out
