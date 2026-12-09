"""Adapter for docs/_replay.py: key.tsv applied to transcription_v2.txt against reading.md (Catalogue #4554)."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription_v2.txt", "reading": "reading.md, reading_p588.md"}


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
    """Two letters (round 25): pp. 585-587, the Naples letter of 17 Feb 1778, and p. 588, the letter written at Turin."""
    key = _load_key()
    words = {"borch-1778-02-17": [], "borch-turin-p588": []}
    label = "borch-1778-02-17"
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line.startswith("# Page 588"):
                label = "borch-turin-p588"
            if not line or line.startswith("#"):
                continue
            if "\t" not in line:
                continue
            _, body = line.split("\t", 1)
            for m in re.finditer(r"\{([^}]+)\}|(\S+)", body):
                if m.group(1) is not None:
                    words[label].append((None, m.group(1)))
                else:
                    tok = m.group(2)
                    if tok in ("/", "\u2014", "[del]"):
                        continue
                    words[label].append((tok, key.get(tok)))
    return [(k, [v]) for k, v in words.items()]


def _body(name, start):
    text = open(os.path.join(HERE, name), encoding="utf-8").read()
    lines = text.splitlines()
    lines = lines[next(i for i, l in enumerate(lines) if l.startswith(start)):]
    body = " ".join(lines)
    body = body.replace("\u27e6", " ").replace("\u27e7", " ")
    body = re.sub(r"\{([^}]+)\}", r" \1 ", body)
    body = re.sub(r"\[\?[^\]]+\]", " # ", body)
    return " ".join(body.split())


def reading():
    return {"borch-1778-02-17": _body("reading.md", "Ce 17"),
            "borch-turin-p588": _body("reading_p588.md", "\u27e6La douane")}
