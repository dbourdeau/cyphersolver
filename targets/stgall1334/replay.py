"""St Gall annotation of 1334 (catalogue 3811), HAB Cod. Guelf. 17.5 Aug. 4°, f. 91v.
Apply the two vowel ciphers of key.tsv to lines 3 and 4 of transcription.txt. Run directly to check: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {"b": ["b"]}   # in line 3, b is a (the cipher) or b (itself): hbbft = habet


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    k = {"L3": {}, "L4": {}}
    for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"):
        k[r["line"]][r["cipher"]] = r["plain"]
    return k


def lines():
    return {s.split(" ", 1)[0]: s.split(" ", 1)[1] for s in read("transcription.txt").splitlines()
            if s.strip() and not s.startswith("#")}


def units(line, word):
    return re.findall(r"•\d|[a-z]", word) if line == "L4" else list(word)


def mechanical():
    k, ls = key(), lines()
    out = []
    for line in ("L3", "L4"):
        words = [[(u, k[line].get(u, u)) for u in units(line, w)] for w in ls[line].split()]
        out.append((line, words))
    return out


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return {"L3": spans[0], "L4": spans[1]}


def check(write=False):
    rows, n, holes = [], 0, 0
    for line, words in mechanical():
        rd = reading()[line].split()
        assert len(rd) == len(words), (line, len(rd), len(words))
        for w, r in zip(words, rd):
            out = "".join(v for _, v in w)
            n += 1
            ok = out == r or all(v == p or (u in POLYPHONY and p in POLYPHONY[u]) for (u, v), p in zip(w, r))
            assert ok and len(out) == len(r), (line, out, r)
            rows.append(f"{line}\t{''.join(u for u, _ in w)}\t{out}\t{r}")
    if write:
        (HERE / "decryption.txt").write_text("# line\tcipher\tkey output\treading\n" + "\n".join(rows) + "\n", encoding="utf-8")
        val = ["# model: la", "# source: transcription.txt + key.tsv (lines 3 and 4)"]
        val += [f"{u}\t{v}" for _, words in mechanical() for w in words for u, v in w]
        (HERE / "validation.tsv").write_text("\n".join(val) + "\n", encoding="utf-8")
    print(f"{n} cipher words (two lines), {holes} holes, {n - holes} read")


if __name__ == "__main__":
    check("--write" in sys.argv)
