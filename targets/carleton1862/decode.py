#!/usr/bin/env python3
"""Decode carleton1862 (Caesar +1 encipherment, shift -1 to decode) and verify counts."""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    with (HERE / "key.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            key[row["cipher"].lower()] = row["plain"].lower()
    return key


def load_passages():
    passages = []
    label = None
    lines = []
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("=="):
            if label is not None:
                passages.append((label, " ".join(lines)))
            label = s.lstrip("=").strip()
            lines = []
        else:
            lines.append(s)
    if label is not None:
        passages.append((label, " ".join(lines)))
    return passages


def decode_word(word, key):
    out = []
    for ch in word:
        if ch.isalpha():
            p = key[ch.lower()]
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out)


def decode_all():
    key = load_key()
    results = []
    for label, text in load_passages():
        words = text.split()
        decoded = [decode_word(w, key) for w in words]
        results.append((label, words, decoded))
    return results


def render_decryption():
    lines = [
        "# Mechanical Caesar (-1) decode of carleton1862 from transcription.txt and key.tsv",
        "# Clerk copyist slips in the War Department fair copy (of->ne, ovtjoftt->nusiness, Bucvsh->Atburg) appear verbatim.",
        "",
    ]
    for label, cwords, pwords in decode_all():
        lines.append(f"== {label}")
        lines.append("CIPHER: " + " ".join(cwords))
        lines.append("PLAIN:  " + " ".join(pwords))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    check = "--check" in sys.argv
    key = load_key()
    res = decode_all()
    total_words = sum(len(cw) for _, cw, _ in res)
    total_letters = sum(sum(ch.isalpha() for ch in w) for _, cw, _ in res for w in cw)
    distinct_letters = len({ch.lower() for _, cw, _ in res for w in cw for ch in w if ch.isalpha()})
    rendered = render_decryption()
    dec_path = HERE / "decryption.txt"
    if check:
        if not dec_path.exists():
            sys.exit("FAIL: decryption.txt missing")
        existing = dec_path.read_text(encoding="utf-8")
        if existing != rendered:
            sys.exit("FAIL: decryption.txt does not match mechanical decode")
        assert total_words == 22, f"expected 22 words, got {total_words}"
        assert total_letters == 92, f"expected 92 letters, got {total_letters}"
        assert distinct_letters == 21, f"expected 21 distinct letters, got {distinct_letters}"
        print(f"OK: carleton1862 decode matches decryption.txt ({total_words} words, {total_letters} letters, {distinct_letters} distinct cipher letters)")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
