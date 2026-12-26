"""Key replay for the 25 December 2026 supplement to targets/nieupoort1655 (10 letters from 3.01.17 inv. 4 & 1665-1667).
Uses strictly gloss_direct entries from supplement_2026-12-25/key_3600px.tsv (parity_order_sandwich and order_single
entries are excluded from mechanical lookup). All existing Brice Dudout files remain untouched.
Run: python replay.py [--write]"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUP = HERE / "supplement_2026-12-25"
SOURCES = {
    "key": "supplement_2026-12-25/key_3600px.tsv",
    "transcription": "supplement_2026-12-25/transcription.txt",
    "reading": "supplement_2026-12-25/reading.md",
}
DIVIDED = True
POLYPHONY = {}


def key():
    rows = csv.DictReader((SUP / "key_3600px.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")
    return {
        r["cipher"].strip(): r["plain"].strip()
        for r in rows
        if r["tier"].strip() in ("gloss_direct", "gloss_direct_reassigned")
    }


def groups():
    out = []
    for s in (SUP / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = s.strip()
        if s and not s.startswith("#"):
            lab, rest = s.split(" ", 1)
            doc = lab.split(".")[0]
            toks = [t.strip() for t in rest.split(",") if t.strip()]
            out.append((doc, toks))
    return out


LABELS = list(dict.fromkeys(doc for doc, _ in groups()))


def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, toks in groups():
        res[lab].append([(t, None if t == "GUTTER" else table.get(t)) for t in toks])
    return [(lab, res[lab]) for lab in LABELS]


def reading():
    text = (SUP / "reading.md").read_text(encoding="utf-8")
    out = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(\S+?):", line)
        if m:
            cur = m.group(1)
        elif cur is not None:
            for span in re.findall(r"⟦([^⟧]+)⟧", line):
                out[cur] = " ".join(span.split())
    return {k: out[k] for k in LABELS if k in out}


if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("".join("#" if v is None else v for _, v in w) for w in words)
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (SUP / "decryption_by_letter.txt").write_text("# key output\n" + "\n".join(rows) + "\n", encoding="utf-8")
