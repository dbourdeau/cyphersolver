"""Van Beuningen (Copenhagen) to De Witt, 1656-1657 (Nationaal Archief 3.01.17 inv. 1536, 1537, 1538).
One cipher word per line in transcription.txt; every sign in key.tsv is gloss_direct.
Run: python replay.py [--write]"""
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
    rows = csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")
    return {r["cipher"].strip(): r["plain"].strip() for r in rows}


def groups():
    out = []
    for s in read("transcription.txt").splitlines():
        s = s.strip()
        if s and not s.startswith("#"):
            lab, rest = s.split(" ", 1)
            doc = lab.split(".")[0]
            out.append((doc, re.findall(r"\d+", rest)))
    return out


LABELS = list(dict.fromkeys(doc for doc, _ in groups()))


def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, toks in groups():
        res[lab].append([(t, table.get(t)) for t in toks])
    return [(lab, res[lab]) for lab in LABELS]


def reading():
    text = read("reading.md")
    out = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(\S+)", line)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            for span in re.findall(r"⟦([^⟧]+)⟧", line):
                out[cur].append(" ".join(span.split()))
    return {k: " ".join(v) for k, v in out.items() if k in LABELS}


if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("".join("#" if v is None else v for _, v in w) for w in words)
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (HERE / "decryption_by_letter.txt").write_text("# key output, one line per letter\n" + "\n".join(rows) + "\n", encoding="utf-8")
