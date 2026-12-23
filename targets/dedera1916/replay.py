"""Antonie Dederová to Anton Dedera, 1914-1918 (catalogue 7128): a letter in two parts in which some letters are written
as digits or strokes. Apply key.tsv to transcription.txt and compare with reading.md. Run: python replay.py [--write]"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True                       # word spaces as on the page
POLYPHONY = {"6": ["b"], "K": ["g"]}   # one sign for d/b; the crossed 8 is k and sometimes g
LABELS = {"P1": "postcard", "P2": "sheet"}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    return [s.split(" ", 1) for s in read("transcription.txt").splitlines() if s.strip() and not s.startswith("#")]


def units(word, k):
    if word == "[#]":
        return [("#", None)]
    if word.startswith("{"):
        return [(None, c) for c in word.strip("{}")]
    return [(c, k[c]) if c in k else (None, c) for c in word.rstrip(".,")]


def mechanical():
    k = key()
    out = {}
    for ln, text in lines():
        out.setdefault(LABELS[ln[:2]], []).extend(units(w, k) for w in text.split())
    return list(out.items())


def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return dict(zip(["postcard", "sheet"], spans))


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum() or c == "#")


def check(write=False):
    alts = {u: {fold(key()[u])} | {fold(x) for x in v} for u, v in POLYPHONY.items()}
    total = holes = 0
    for label, words in mechanical():
        rw = [w for w in reading()[label].split() if fold(w.replace("[", "").replace("]", ""))]
        assert len(rw) == len(words), (label, len(rw), len(words))
        for us, r in zip(words, rw):
            total += 1
            if set(r) == {"#"} or "[" in r:
                holes += 1
                if set(r) == {"#"}:
                    continue
            plain = fold(re.sub(r"\[[^\]]*\]", "", r))
            mech = "".join(fold(v) if (u is None or u not in alts) else "?" for u, v in us)
            assert len(mech) == len(plain) or "[" in r, (label, r, mech)
            if "[" not in r:
                for (u, v), c in zip(us, plain):
                    ok = c == fold(v) if (u is None or u not in alts) else c in alts[u]
                    assert ok, (label, r, u, v, c)
    if write:
        rows = [f"{ln}\t{t}\t{' '.join(''.join('#' if v is None else v for u, v in units(w, key())) for w in t.split())}"
                for ln, t in lines()]
        (HERE / "decryption.txt").write_text("# line\ttranscription\tkey output (first value of each sign)\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"{total} words, {holes} holes, {total - holes} read ({(total - holes) / total:.3f})")


if __name__ == "__main__":
    check("--write" in sys.argv)
