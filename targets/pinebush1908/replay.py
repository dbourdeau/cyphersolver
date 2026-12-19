"""Florence Miller postcard, Pine Bush, 31 Aug 1908 (catalogue 5315). Apply key.tsv to transcription.txt.
Run directly to check the files: python replay.py [--write]   (--write regenerates decryption.txt and validation.tsv)"""
import collections
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
DOC = "5315"


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    return {r["sign"]: (r["letter"] or None) for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}


def lines():
    for s in read("transcription.txt").splitlines():
        if s.strip() and not s.startswith("#"):
            label, rest = s.split(" ", 1)
            yield label, rest


def cipher_words():
    """[(label, [sign, ...])] for the message rows R1-R8; R0 and the closing HDOT are initials, outside the count."""
    out, cur, lab = [], [], None
    for label, rest in lines():
        if label == "R0":
            continue
        rest = re.sub(r"\{[^}]*\}", " , ", rest)
        for t in rest.replace(",", " , ").replace(".", " . ").split():
            if t in {",", "."}:
                if cur:
                    out.append((lab, cur)); cur = []
                continue
            if t == "HDOT":
                continue
            t = t.rstrip("|")
            if not cur:
                lab = label
            cur.append(t)
    if cur:
        out.append((lab, cur))
    return out



def reading_words():
    return " ".join(re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))).split()


def mechanical():
    k = key()
    rw = reading_words()
    signs = [s for _, w in cipher_words() for s in w]
    out, i = [], 0
    for w in rw:
        n = len(re.sub(r"[^a-z#]", "", re.sub(r"\[([a-z]+)\]", r"\1", w.lower())))
        out.append([(s, None if s == "?" else k[s]) for s in signs[i:i + n]])
        i += n
    assert i == len(signs), (i, len(signs))
    return [(DOC, out)]


def reading():
    return {DOC: " ".join(reading_words())}


def check(write=False):
    k = key()
    words = mechanical()[0][1]
    rw = reading_words()
    holes = 0
    rows = []
    for w, r in zip(words, rw):
        out = "".join(v or "?" for _, v in w)
        plain = re.sub(r"[^a-z#]", "", re.sub(r"\[([a-z]+)\]", r"\1", r.lower()))
        hole = "[" in r or "#" in r
        holes += hole
        for (s, v), p in zip(w, plain):
            assert hole or v == p, (w, r)
        rows.append(f"{' '.join(s for s, _ in w)}\t{out}\t{r}")
    seen = collections.Counter(s for w in words for s, _ in w)
    for row in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"):
        if row["sign"] not in {"EYE", "HDOT"}:
            assert int(row["seen"]) == seen.get(row["sign"], 0), (row["sign"], row["seen"], seen.get(row["sign"], 0))
    n = len(rw)
    if write:
        (HERE / "decryption.txt").write_text("# signs\tkey output\treading\n" + "\n".join(rows) + "\n", encoding="utf-8")
        val = ["# model: en-modern", "# source: transcription.txt + key.tsv (message rows; ? and initials left out)"]
        val += [f"{s}\t{v}" for w in words for s, v in w if v]
        (HERE / "validation.tsv").write_text("\n".join(val) + "\n", encoding="utf-8")
    print(f"{n} cipher words, {holes} hole(s), {n - holes} read ({(n - holes) / n:.3f}); signs per key value:", dict(seen))


if __name__ == "__main__":
    check("--write" in sys.argv)
