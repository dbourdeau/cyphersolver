"""Adapter for docs/_replay.py: palacios1876 (Catalogue #13025).

Since 28 December 2026 each telegram is one unit (labels T1 to T8). Before that every line was one, so a word cut by the
end of a line was counted as two words. A word ends at a separator w, or where a line in clear text stands between."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
# lines before which clear text stands on the sheet, so a new word begins although no w is written
CLEAR_BEFORE = {"T4_L05", "T4_L08", "T4_L09", "T4_L10b"}
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if parts[0].strip() == "cipher":
                continue
            val = parts[1].strip()
            key[parts[0].strip()] = " " if val == "<space>" else val
    return key


def _lines():
    """[(line label, [sign, ...])] in the order of the transcription."""
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            lbl, rest = line.split(":", 1)
            out.append((lbl.strip(), rest.split()))
    return out


def mechanical():
    key = _load_key()
    tele = {}
    for lbl, toks in _lines():
        signs = tele.setdefault(lbl.split("_")[0], [])
        if lbl in CLEAR_BEFORE:
            signs.append("w")
        signs += toks
    out = []
    for name, signs in tele.items():
        words, cur = [], []
        for t in signs + ["w"]:
            if t != "w":
                cur.append((t, key.get(t)))
            elif cur:
                words.append(cur)
                cur = []
        out.append((name, words))
    return out


def reading():
    lines = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"^#\s*@(T\d+_L\d+[a-z]?)\s*:\s*(.+)$", line.strip())
            if m:
                lines[m.group(1)] = m.group(2).strip()
    out, open_word = {}, {}
    for lbl, toks in _lines():
        name = lbl.split("_")[0]
        joined = open_word.get(name) and toks[0] != "w" and lbl not in CLEAR_BEFORE
        out[name] = out.get(name, "") + ("" if joined else " ") + lines.get(lbl, "")
        open_word[name] = toks[-1] != "w"
    return {k: v.strip() for k, v in out.items()}
