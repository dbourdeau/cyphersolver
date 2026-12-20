"""Adapter for docs/_replay.py: 1906 Circuit de la Sarthe Grand Prix postcard to Mlle A. Calvet (Catalogue #7190)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {
    "1": ["a", "à"],
    "2": ["e", "é", "ê"],
    "4": ["o", "ô"],
}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, val = line.split("\t", 1)
            key[code.strip()] = val.strip()
    return key


def _tokenize_line(body, key):
    # Split on spaces, hyphens, and apostrophes to match docs/_replay.py reading tokenizer
    cleaned = body.replace("..!", "").replace("!", "").replace(".", "")
    parts = [p for p in re.split(r"[\s'\-]+", cleaned) if p]
    groups = []
    for p in parts:
        toks = []
        for ch in p:
            if ch in ('A', 'M') and ch in key:
                toks.append(ch)
            elif ch.lower() in key:
                toks.append(ch.lower())
        if toks:
            groups.append(toks)
    return groups


def cipher_lines():
    key = _load_key()
    lines = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                _, line = line.split(":", 1)
            groups = _tokenize_line(line.strip(), key)
            if groups:
                lines.append(groups)
    return lines


def literal_lines():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                _, line = line.split(":", 1)
            groups = _tokenize_line(line.strip(), key)
            if groups:
                out.append(" ".join("".join(key[t] for t in g) for g in groups))
    return out


def reading_lines():
    lines = []
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s.startswith("# @L"):
                _, body = s.split(":", 1)
                lines.append(body.strip())
    return lines


def replay():
    return cipher_lines(), _load_key(), reading_lines()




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
                groups = _tokenize_line(rest.strip(), key)
                words = [[(t, key.get(t)) for t in g] for g in groups]
                out.append((lbl.strip(), words))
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
    for ln in literal_lines():
        print(ln)
