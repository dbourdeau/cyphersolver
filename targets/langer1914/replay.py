"""Postcard to Mrs. Emil Langer, Vágújhely 13 May 1914 (catalogue 5504).
Apply key.tsv to transcription.txt and compare with reading.md. Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = False   # the card keeps no word spaces
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]


def mechanical():
    k = key()
    units = []
    for _, text in lines():
        for c in text:
            if c in ",.":
                continue
            units.append((c, None) if c == "#" else (c, k[c]))
    return [("card", [units])]


def reading():
    return {"card": re.search(r"⟦([^⟧]+)⟧", read("reading.md")).group(1)}


def check(write=False):
    mech = "".join("#" if v is None else v for u, v in mechanical()[0][1][0])
    rd = reading()["card"]
    assert mech == rd.replace(" ", ""), "key output and reading differ"
    words = rd.split()
    holes = sum("#" in w for w in words)
    if write:
        rows = [f"{ln}\t{t}\t{''.join('#' if c == '#' else key()[c] for c in t if c not in ',.')}" for ln, t in lines()]
        (HERE / "decryption.txt").write_text("# line\tcipher\tkey output\n" + "\n".join(rows) + "\n", encoding="utf-8")
        val = ["# model: none (Slovak, no repo model)", "# source: transcription.txt + key.tsv"]
        val += [f"{u}\t{v}" for u, v in mechanical()[0][1][0] if v]
        (HERE / "validation.tsv").write_text("\n".join(val) + "\n", encoding="utf-8")
    print(f"{len(words)} words in the reading, {holes} with a hole, {len(words) - holes} read ({(len(words) - holes) / len(words):.3f})")


if __name__ == "__main__":
    check("--write" in sys.argv)
