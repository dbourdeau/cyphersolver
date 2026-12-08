"""Adapter for docs/_replay.py: key.tsv applied to transcription_v2.txt against reading.md (Catalogue #4554)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_v2.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, val = line.split("	", 1)
            key[code] = "" if val == "-" else val
    return key


def mechanical():
    key = _load_key()
    word = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "\t" not in line:
                continue
            _, body = line.split("\t", 1)
            for m in re.finditer(r"\{([^}]+)\}|(\S+)", body):
                if m.group(1) is not None:
                    word.append((None, m.group(1)))
                else:
                    tok = m.group(2)
                    if tok in ("/", "\u2014", "[del]"):
                        continue
                    word.append((tok, key.get(tok)))
    return [("borch-1778-02-17", [word])]


def reading():
    text = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    lines = text.splitlines()
    lines = lines[next(i for i, l in enumerate(lines) if l.startswith("Ce 17")):]
    body = " ".join(lines)
    body = body.replace("⟦", " ").replace("⟧", " ")
    body = re.sub(r"\{([^}]+)\}", r" \1 ", body)
    body = re.sub(r"\[\?[^\]]+\]", " # ", body)
    return {"borch-1778-02-17": " ".join(body.split())}
