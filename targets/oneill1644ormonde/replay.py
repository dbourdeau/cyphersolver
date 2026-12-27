"""Daniel O'Neill to Ormonde, 13 August 1644, and propositions, as printed in Gilbert, Contemporary History of Affairs in Ireland, vol. I, part II (1879), pp. 595-599.
One line of transcription.txt is one cipher word. Every number is looked up in key.tsv; an empty value is a null; letters in round brackets
stand in clear inside a cipher word. Run: python replay.py [--write]   (--write rewrites decryption_by_letter.txt)"""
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

def signs(k, g):
    return g.split()

def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, k, g in groups():
        res[lab].append([(t, t[1:-1] if t[0] == "(" else table.get(t)) for t in signs(k, g)])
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
        (HERE / "decryption_by_letter.txt").write_text("# key output, one line per text\n" + "\n".join(rows) + "\n", encoding="utf-8")
