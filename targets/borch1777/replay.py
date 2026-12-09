"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt against reading.md (catalogue 4567)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
# 531 is glossed 'ho' (honorable) as well as 'mo' on the 22 July 1777 letter, rkps 90 p. 519.
POLYPHONY = {"531": ["ho"]}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            code, val = line.split("\t", 1)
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
            _, body = line.split("\t", 1)
            for m in re.finditer(r"\{([^}]+)\}|(\S+)", body):
                if m.group(1) is not None:
                    word.append((None, m.group(1)))
                else:
                    tok = m.group(2)
                    word.append((tok, key.get(tok)))
    return [("borch-1777-06-08", [word])]


def reading():
    text = open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8").read()
    lines = [l for l in text.splitlines() if l.lstrip().startswith("⟦")]
    body = " ".join(lines)
    body = body.replace("⟦", " ").replace("⟧", " ")
    body = re.sub(r"\{([^}]+)\}", r" \1 ", body)
    body = re.sub(r"\[\?[^\]]+\]", " # ", body)
    return {"borch-1777-06-08": " ".join(body.split())}
