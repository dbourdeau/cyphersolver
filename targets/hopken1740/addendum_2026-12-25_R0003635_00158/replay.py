"""Key replay for Höpken & Carlson R0003635_00158 (early 1741, Cat. #2247).

Parses the line-by-line reading directly from reading.md and tests it against
key_1742.tsv and transcription.txt.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key_1742.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}


def load_key():
    mp = {}
    for line in (HERE / "../key_1742.tsv").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) >= 2 and p[0].strip().isdigit():
            mp[p[0].strip()] = p[1].strip()
    return mp


def mechanical():
    mp = load_key()
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "|" not in line:
            continue
        label, body = [x.strip() for x in line.split("|", 1)]
        units = []
        for tok in body.split():
            if tok.startswith("<") and tok.endswith(">"):
                units.append((None, tok[1:-1]))
            else:
                units.append((tok, mp.get(tok)))
        out.append((label, [units]))
    return out


def reading():
    parsed = {}
    pat = re.compile(r"^-\s+`([^`]+)`:\s+(.*)$")
    for line in (HERE / "reading.md").read_text(encoding="utf-8").splitlines():
        m = pat.match(line.strip())
        if m:
            parsed[m.group(1).strip()] = m.group(2).strip()
    assert parsed, "No line-by-line entries parsed from reading.md"
    return parsed
