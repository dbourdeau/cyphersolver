"""Pinckney to Jefferson, 4 June 1805, and Erving to Madison, 29 October 1807: coded lines as printed by Founders Online.
Each printed group is one cipher word; its signs are looked up one by one in key.tsv. Values marked "placed" in key.tsv (put in by
order and sense, not attested) are NOT used: those signs come out as #. Run: python replay.py [--write]   (--write rewrites decryption_by_letter.txt)"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def key(placed=False):
    rows = csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")
    table = {r["cipher"]: r["plain"] for r in rows if placed or not r["note"].startswith("placed")}
    table["+s"] = "s"  # the triangle after a number marks the plural
    return table

def groups():
    out = []
    for s in read("transcription.txt").splitlines():
        if s.strip() and not s.startswith("#"):
            label, k, g = s.split(" ", 2)
            out.append((label.split(".")[0], k, g))
    return out

LABELS = list(dict.fromkeys(l for l, _, _ in groups()))

def signs(k, g):
    return re.findall(r"\d+|\+s", g)

def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, k, g in groups():
        res[lab].append([(t, table.get(t)) for t in signs(k, g)])
    return [(lab, res[lab]) for lab in LABELS]

def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", read("reading.md"))
    return {lab: " ".join(s.split()) for lab, s in zip(LABELS, spans)}

if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("".join("#" if v is None else v for _, v in w) for w in words)
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (HERE / "decryption_by_letter.txt").write_text("# key output, one line per letter\n" + "\n".join(rows) + "\n", encoding="utf-8")
