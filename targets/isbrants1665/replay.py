"""Johan Isbrants (Stockholm) to Johan de Witt, June 1665 (Nationaal Archief 3.01.17 inv. 2029, scans 0005L & 0003L).
In June 1665 Isbrants mixed his five alphabet tables (33-37) without indicators, producing an accidental 5-way
polyphonic cipher; POLYPHONY below declares the exact gloss-attested letter set per sign from key.tsv.
Run: python replay.py [--write]"""
import collections
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = False


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def load_key():
    primary = {}
    alts = collections.defaultdict(list)
    for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t"):
        c, p = r["cipher"].strip(), r["plain"].strip()
        if p not in alts[c]:
            alts[c].append(p)
    # All five tables (33-37) carry equal weight in June 1665; choose Table 37 'n' as primary for '14'
    # so DP alignment breaks the tie between geen and gelegentheyt without changing the polyphonic set.
    for c, vs in alts.items():
        if c == "14" and "n" in vs:
            primary[c] = "n"
        else:
            primary[c] = vs[0]
    poly = {c: [v for v in vs if v != primary[c]] for c, vs in alts.items() if len(vs) > 1}
    return primary, poly


PRIMARY, POLYPHONY = load_key()


def passages():
    out = []
    for s in read("transcription.txt").splitlines():
        s = s.strip()
        if s and not s.startswith("#"):
            lab, rest = s.split(" ", 1)
            toks = [t.strip() for t in rest.split(",") if t.strip()]
            out.append((lab, toks))
    return out


LABELS = [lab for lab, _ in passages()]


def mechanical():
    out = []
    for lab, toks in passages():
        word = [(t, None if t == "BLOT" else PRIMARY.get(t)) for t in toks]
        out.append((lab, [word]))
    return out


def reading():
    text = read("reading.md")
    by_doc = {}
    cur = None
    for line in text.splitlines():
        m = re.match(r"^##\s+(\S+)", line)
        if m:
            cur = m.group(1)
            by_doc[cur] = []
        elif cur is not None:
            for span in re.findall(r"⟦([^⟧]+)⟧", line):
                by_doc[cur].append(" ".join(span.split()))
    res = {}
    for doc, spans in by_doc.items():
        doc_labs = [lab for lab in LABELS if lab.startswith(doc + ".")]
        for lab, sp in zip(doc_labs, spans):
            res[lab] = sp
    return res


if __name__ == "__main__":
    rows = []
    for lab, words in mechanical():
        out = " ".join("#" if v is None else v for _, v in words[0])
        rows.append(f"{lab}\t{out}")
        print(lab, out)
    if "--write" in sys.argv:
        (HERE / "decryption_by_letter.txt").write_text("# primary-table key output (see key.tsv for full 5-table sets)\n" + "\n".join(rows) + "\n", encoding="utf-8")
