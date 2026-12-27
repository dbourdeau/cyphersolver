"""Wellcome MS.563, last leaf: a book list with its vowels in a stroke-count cipher (S1-S5 = a e i o u).
Apply key.tsv to transcription.txt (clear letters pass through) and compare with the last line of reading.md.
Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True  # word gaps as written
POLYPHONY = {}
LABELS = ["330"]


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["cipher"]: (r["plain"] or None) for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]


def unit(tok, k):
    t = tok if tok in k else (tok.rstrip("?") if len(tok) > 1 else tok)
    if t in k:
        return ("sign:" + t, k[t])
    if t == "?":
        return ("clear:?", None)
    return ("clear:" + t, t.lower())


def mechanical():
    k = key()
    words = []
    for _, text in lines():
        for w in text.split(" | "):
            words.append([unit(t, k) for t in w.split()])
    return [(LABELS[0], words)]


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return {LABELS[0]: " ".join(spans[-1].split())}


def out(word):
    return "".join(v or "#" for _, v in word)


def check(write=False):
    total = holes = 0
    for lab, words in mechanical():
        rw = reading()[lab].split()
        assert len(rw) == len(words), (lab, len(rw), len(words))
        for us, r in zip(words, rw):
            total += 1
            if "#" in r:
                holes += 1
                continue
            assert r.lower() == out(us), (r, out(us))
    if write:
        k = key()
        rows = []
        for ln, t in lines():
            dec = " ".join(out([unit(x, k) for x in w.split()]) for w in t.split(" | "))
            rows.append(f"{ln}\t{t}\t{dec}")
        (HERE / "decryption.txt").write_text(
            "# line\ttranscription\tkey output (clear letters as written; # = sign or letter with no value)\n"
            + "\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print(f"{total} cipher words, {holes} with a hole, {total - holes} read with nothing supplied")


if __name__ == "__main__":
    check("--write" in sys.argv)
