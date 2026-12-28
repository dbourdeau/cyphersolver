#!/usr/bin/env python3
"""Key replay hook for docs/_replay.py on targets/macdonald1900_consular."""
from pathlib import Path
from decode import load_key, load_tokens, decode_tokens

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_img255.txt, transcription_img259.txt",
    "reading": "reading_img255.md, reading_img259.md",
}

DOCS = ["img255", "img259"]


def mechanical():
    key = load_key(HERE / "key.tsv")
    out = []
    for slug in DOCS:
        toks = load_tokens(HERE / f"transcription_{slug}.txt")
        dec = decode_tokens(toks, key, slug=slug)
        words = []
        for code, val in dec:
            if code is None:
                if val in ("HEADER_1091", "FILLER"):
                    continue
                words.append([(None, val)])
            elif val in ("full stop", "end sign"):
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
