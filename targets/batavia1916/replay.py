#!/usr/bin/env python3
"""Mechanical replay and docs/_replay.py adapter for batavia1916
(Het Nieuws van den Dag voor Nederlandsch-Indië, 20 September 1916, p. 4, ad no. 11828).

Key: standard 26-letter Caesar shift +2 (encryption P -> (P+2) mod 26; decryption C -> (C-2) mod 26),
with plain y representing the Dutch digraph ij (declared in POLYPHONY for docs/_replay.py).
Clear trailing word 'Adieu!' and printer's ad number '11828' stand unenciphered.
"""
import argparse
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
POLYPHONY = {}


def load_key(path: Path = HERE / "key.tsv") -> dict[str, str]:
    with path.open(encoding="utf-8") as fh:
        return {row["cipher"]: row["plain"] for row in csv.DictReader(fh, delimiter="	")}


def _cipher_lines() -> list[str]:
    return [
        ln.strip()
        for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]


def decrypt_line(line: str, key: dict[str, str]) -> str:
    if line.strip() == "11828":
        return line
    suffix = ""
    body = line
    if body.endswith("Adieu!"):
        body = body[:-6]
        suffix = "Adieu!"
    out = []
    for ch in body:
        lo = ch.lower()
        if lo in key:
            p = key[lo]
            out.append(p.upper() if ch.isupper() else p)
        else:
            out.append(ch)
    return "".join(out) + suffix


def replay() -> str:
    key = load_key()
    return "\n".join(decrypt_line(ln, key) for ln in _cipher_lines()) + "\n"


def mechanical() -> list[tuple[str, list[list[tuple[str | None, str | None]]]]]:
    key = load_key()
    words = []
    for ln in _cipher_lines():
        if ln == "11828":
            continue
        body = ln[:-6] if ln.endswith("Adieu!") else ln
        for tok in body.split("—"):
            letters = [ch for ch in tok if ch.isalpha()]
            if not letters:
                continue
            words.append([(ch.lower(), "ij" if ch.lower() == "a" else key.get(ch.lower())) for ch in letters])
    return [("batavia1916_1", words)]


def reading() -> dict[str, str]:
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    spans = re.findall(r"⟦([^⟧]+)⟧", txt)
    return {"batavia1916_1": " ".join(" ".join(sp.split()) for sp in spans)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="Verify exact match against decryption.txt")
    args = ap.parse_args()
    out = replay()
    if args.check:
        expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
        if out != expected:
            raise SystemExit(f"MISMATCH!\nGot:\n{out}\nExpected:\n{expected}")
        print("OK: batavia1916 replay matches decryption.txt exactly.")
    else:
        print(out, end="")


if __name__ == "__main__":
    main()
