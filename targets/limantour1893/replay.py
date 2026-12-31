"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt against reading.md (catalogue 11956)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}

CIPHER_WORDS = {
    "abducing", "oxgoad", "promenade", "packsaddle", "profligacy", "homilies",
    "oppressing", "opobalsam", "opsiometer", "oracular", "macrouran",
    "unspotted", "toryism",
}


def _load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for i, line in enumerate(fh):
            line = line.strip()
            if i == 0 or not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            code, _, replay_val, status = parts[0], parts[1], parts[2], parts[3]
            if status == "anchored" and replay_val != "?":
                key[code] = replay_val
    return key


def _diplomatic_lines():
    out = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        lines = [ln.rstrip("\n") for ln in fh]
    in_body = False
    lnum = 0
    for ln in lines:
        if not ln.startswith("#"):
            break
        if "Frankfurt Main" in ln:
            in_body = True
        if in_body:
            body = ln.lstrip("#").strip()
            if not body:
                break
            lnum += 1
            out.append((f"Libro1_187_L{lnum:02d}", body))
    return out


def mechanical():
    key = _load_key()
    out = []
    for lid, body in _diplomatic_lines():
        units = []
        for raw in body.split():
            tok = raw.strip(".,;:?!-")
            if not tok:
                continue
            low = tok.lower()
            if low in CIPHER_WORDS:
                units.append((low, key.get(low)))
            else:
                units.append((None, tok))
        out.append((lid, [units]))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"^- \*\*(Libro1_187_L\d+):\*\*\s*(.*)$", line.strip())
            if not m:
                continue
            lid, rest = m.group(1), m.group(2)
            rest = re.sub(r"\[\?[^\]]+\]", "#", rest)
            rest = rest.replace("\u27e6", "").replace("\u27e7", "")
            out[lid] = " ".join(rest.split())
    return out
