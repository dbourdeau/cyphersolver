"""Adapter for docs/_replay.py: key replay for hpbk1901 (System B sheets HPBK 483 and 599 via key_sysb.tsv). Split from mabeyn1902 in the round-31 review; the System A sheets 550 and 595 moved to mabeyn1901."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {
    "54": ["dh"],
}
SOURCES = {
    "key": "key_sysb.tsv",
    "transcription": "transcription_483.txt + transcription_599.txt",
    "reading": "reading.md",
}

OTTOMAN_TO_ASCII = {
    "ا": "al", "آ": "al", "ب": "ba", "پ": "pa", "ت": "ta", "ث": "th",
    "ج": "ji", "چ": "ch", "ح": "ha", "خ": "kh", "د": "da",
    "ذ": "dh", "ر": "ra", "ز": "za", "ژ": "zh", "س": "si",
    "ش": "sh", "ص": "sa", "ض": "dd", "ط": "tt", "ظ": "zz",
    "ع": "ay", "غ": "gh", "ف": "fa", "ق": "qa", "ك": "ka",
    "گ": "ga", "ڭ": "ng", "ل": "la", "م": "mi", "ن": "nu",
    "و": "wa", "ه": "he", "ي": "ya", "ى": "ya", "ء": "hm",
    "ة": "he", "أ": "al", "إ": "al", "ئ": "ya",
}


def _to_ascii(s):
    return "".join(OTTOMAN_TO_ASCII.get(ch, "") for ch in s)


def _read_line_to_ascii(line):
    s = re.sub(r"\[\?[^\]]*\]", " # ", line)
    s = s.replace("⟦", " ").replace("⟧", " ")

    def repl_sub(m):
        inner = m.group(1)
        if ">" in inner:
            inner = inner.split(">", 1)[1]
        return "[" + _to_ascii(inner) + "]"

    s = re.sub(r"\[([^\]]+)\]", repl_sub, s)
    out = []
    for tok in s.split():
        if tok == "#":
            out.append("#")
        else:
            buf = []
            for ch in tok:
                if ch in "[]#" or ("a" <= ch <= "z"):
                    buf.append(ch)
                elif ch in OTTOMAN_TO_ASCII:
                    buf.append(OTTOMAN_TO_ASCII[ch])
            w = "".join(buf)
            if w:
                out.append(w)
    return " ".join(out)


def _is_raw_sysa(tok):
    return tok.isdigit() and 4 <= len(tok) <= 5


def _shift_base9(raw, edition, delta):
    if len(raw) != 5 or not raw.isdigit() or "0" in raw:
        return raw
    p1, p2 = int(raw[0]) - 1, int(raw[1]) - 1
    idx = (p1 * 9 + p2 + delta) % 81
    np1, np2 = divmod(idx, 9)
    return f"{edition}_{np1 + 1}{np2 + 1}{raw[2:]}"


def _load_key(fname):
    key = {}
    with open(os.path.join(HERE, fname), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            p = line.split("\t")
            if p[4] == "anchored" and p[2] != "?":
                key[p[0]] = p[2]
    return key


def mechanical():
    key_sysb = _load_key("key_sysb.tsv")
    out = []
    # 2. HPBK 483 & 599 (System B)
    for fn in ("transcription_483.txt", "transcription_599.txt"):
        with open(os.path.join(HERE, fn), encoding="utf-8") as fh:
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
                        if tok.isdigit():
                            units.append((tok, key_sysb.get(tok)))
                        else:
                            asc = _to_ascii(tok)
                            if asc:
                                units.append((None, asc))
                out.append((lid, [units]))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith("- **HPBK_"):
                continue
            m = re.match(r"^- \*\*([^:]+):\*\*\s*(.*)$", line)
            if not m:
                continue
            out[m.group(1)] = _read_line_to_ascii(m.group(2))
    return out
