"""Kronauer Stammbuch (catalogue 2836): fol. 28r in a cursive sign alphabet and fol. 24r in a dotted stroke alphabet.
Apply key.tsv to transcription.txt and compare with reading.md. Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True                          # word gaps as written
POLYPHONY = {"S02": ["p"], "S19": ["v"]}   # one sign for b/p and one for u/v, as the writer used them
LABELS = ["28r", "24r"]


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]


def code(tok):
    return tok.lstrip("^").rstrip("?")


def mechanical():
    k = key()
    out = {lab: [] for lab in LABELS}
    for ln, text in lines():
        for w in text.split(" | "):
            out[ln.split(".")[0]].append([(code(t), k.get(code(t))) for t in w.split()])
    return [(lab, out[lab]) for lab in LABELS]


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return {lab: " ".join(s.split()) for lab, s in zip(LABELS, spans)}


def fold(s):
    return re.sub(r"[^a-z0-9#]", "", s.lower())


def check(write=False):
    total = holes = 0
    for lab, words in mechanical():
        rw = reading()[lab].split()
        assert len(rw) == len(words), (lab, len(rw), len(words))
        for us, r in zip(words, rw):
            total += 1
            f = fold(r)
            assert len(f) == len(us), (lab, r, us)
            if set(f) == {"#"}:
                holes += 1
                continue
            for (u, v), c in zip(us, f):
                ok = c == "#" or c == fold(v or "") or c in POLYPHONY.get(u, [])
                assert ok, (lab, r, u, v, c)
    if write:
        k = key()
        rows = [f"{ln}\t{t}\t{' '.join(''.join(k.get(code(x), '#') for x in w.split()) for w in t.split(' | '))}" for ln, t in lines()]
        (HERE / "decryption.txt").write_text("# line\ttranscription\tkey output (first value of each sign; # = no value)\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"{total} words, {holes} unread, {total - holes} read")


if __name__ == "__main__":
    check("--write" in sys.argv)
