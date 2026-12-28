#!/usr/bin/env python3
"""Key replay hook for docs/_replay.py on targets/macdonald1900_5fig."""
from pathlib import Path
from decode import load_key, load_tokens, decode_tokens

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_img049.txt, transcription_img069.txt, transcription_img073.txt",
    "reading": "reading_img049.md, reading_img069.md, reading_img073.md",
}

DOCS = ["img049", "img069", "img073"]


def mechanical():
    key = load_key(HERE / "key.tsv")
    out = []
    for slug in DOCS:
        toks = load_tokens(HERE / f"transcription_{slug}.txt")
        dec = decode_tokens(toks, key)
        words = []
        for code, val in dec:
            if code is None:
                words.append([(None, val)])
            elif val in ("full stop", "end sign"):
                # Non-lexical punctuation / transmission terminator omitted from letter stream
                continue
            elif val is None:
                words.append([(code, None)])
            else:
                words.append([(code, val)])
        out.append((slug, words))
    return out


def _extract_reading_text(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    in_sec = False
    buf = []
    for line in lines:
        if line.strip() == "## Decoded text":
            in_sec = True
            continue
        if in_sec and line.startswith("## "):
            break
        if in_sec and line.strip():
            buf.append(line.strip())
    return " ".join(buf)


def reading():
    return {slug: _extract_reading_text(HERE / f"reading_{slug}.md") for slug in DOCS}
