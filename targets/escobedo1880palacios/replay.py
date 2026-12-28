"""Adapter for docs/_replay.py: escobedo1880palacios (Catalogue #13040)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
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
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                toks = [t for t in rest.strip().split() if t]
                out.append((lbl.strip(), [[(t, key.get(t)) for t in toks]]))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out


if __name__ == "__main__":
    for lbl, words in mechanical():
        pairs = [p for w in words for p in w]
        dec = "".join(v if v is not None else "?" for _, v in pairs)
        mapped = sum(1 for _, v in pairs if v is not None)
        print(f"{lbl}: {mapped}/{len(pairs)} mapped -> {dec}")
    print("Reading:", reading())
