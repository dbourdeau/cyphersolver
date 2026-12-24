"""Giuseppe Mazzini to Felice Dagnino, Genoa, 7 January 1868 and 21 May 1869 (catalogue 11065 and one letter not catalogued): a stanza of Orlando furioso as key; ammunition, and a worker for Milan: number cipher, key Ariosto, Orlando furioso XLI 8 (KEY_TEXTS.md).
A Roman numeral picks a line of the key text, each Arabic number a letter of that line; a group with no
Roman numeral goes on with the line last named. key.tsv lists every (key, line, position) -> letter.
Run: python replay.py [--write]   (prints the key output per letter; --write rewrites decryption_by_letter.txt)"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
ROM = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11, 'XII': 12, 'XIII': 13, 'XIV': 14}
TOKEN = re.compile(r'[IVXL]+|\d+')

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def key():
    return {r["cipher"]: r["plain"] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}

def groups():
    out = []
    for s in read("transcription.txt").splitlines():
        if s.strip() and not s.startswith("#"):
            label, k, g = s.split(" ", 2)
            out.append((label.split(".")[0], k, g))
    return out

LABELS = list(dict.fromkeys(l for l, _, _ in groups()))

def units(g, k, cur, table):
    out = []
    for t in TOKEN.findall(g.split(", etc.")[0]):
        if t.isdigit():
            u = f"{k}.{cur if isinstance(cur, int) else '?'}.{t}"
            out.append((u, table.get(u)))
        else:
            cur = ROM.get(t, "?")
    return out, cur

def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    cur, last = None, None
    for lab, k, g in groups():
        if lab != last:
            cur, last = None, lab
        w, cur = units(g, k, cur, table)
        res[lab].append(w)
    return [(lab, res[lab]) for lab in LABELS]

def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return {lab: " ".join(s.split()) for lab, s in zip(LABELS, spans)}

if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("".join(v or "#" for _, v in w) for w in words)
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (HERE / "decryption_by_letter.txt").write_text("# key output, one line per letter\n" + "\n".join(rows) + "\n", encoding="utf-8")
