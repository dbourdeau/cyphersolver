"""Wellcome MS.105 (catalogue 3900), f. 101v col. 2: nine cipher words in four Latin recipes.
Apply key.tsv to transcription.txt and compare with the replay line of reading.md. Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True  # word gaps as written
POLYPHONY = {}
LABELS = ["101v"]

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def key():
    return {r["cipher"]: (r["plain"] or None) for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}

def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]

def code(tok):
    return tok.rstrip("?")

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

def check(write=False):
    total = holes = 0
    for lab, words in mechanical():
        rw = reading()[lab].split()
        assert len(rw) == len(words), (lab, len(rw), len(words))
        for us, r in zip(words, rw):
            total += 1
            plain = re.sub(r"\[[a-z]+\]", "", r)          # a marked supplied letter is not a sign
            assert len(plain) == len(us), (r, us)
            if "#" in plain or plain != r:
                holes += 1
            for (u, v), c in zip(us, plain):
                assert c == "#" or c == (v or "#"), (r, u, v, c)
    if write:
        k = key()
        rows = [f"{ln}\t{t}\t{' '.join(''.join(k.get(code(x)) or '#' for x in w.split()) for w in t.split(' | '))}" for ln, t in lines()]
        (HERE / "decryption.txt").write_text("# line\ttranscription\tkey output (# = sign with no value)\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"{total} cipher words, {holes} with a hole, {total - holes} read with nothing supplied")

if __name__ == "__main__":
    check("--write" in sys.argv)
