"""VOC Secret Committee wartime cipher letters (January-March 1782, inv. 4537) and recognition signal (9 September 1756, inv. 4532) in the 1749 key (inv. 4532).
Run via: python docs/_replay.py voc1782 --check"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = False
POLYPHONY = {}


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    rows = csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")
    return {r["cipher"].strip(): r["plain"].strip() for r in rows}


def load_docs():
    docs = []
    cur_doc = None
    cur_toks = []
    for raw in read("transcription.txt").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        m = re.match(r"^==\s+(\S+)\s+==$", s)
        if m:
            if cur_doc is not None:
                docs.append((cur_doc, cur_toks))
            cur_doc = m.group(1)
            cur_toks = []
            continue
        if ":" in s and cur_doc is not None:
            _, rest = s.split(":", 1)
            cur_toks.extend(rest.split())
    if cur_doc is not None:
        docs.append((cur_doc, cur_toks))
    return docs


def mechanical():
    table = key()
    out = []
    for doc_id, toks in load_docs():
        units = []
        for tok in toks:
            if tok == "[DEL]" or tok.startswith("[DEL:") or tok.startswith("[MARGIN:"):
                continue
            if tok.startswith("[?"):
                units.append((tok, None))
            elif tok in table:
                units.append((tok, table[tok]))
            else:
                m = re.match(r"^[+^]?(\d+)[.,;:]?$", tok)
                if m:
                    n = m.group(1)
                    units.append((n, table.get(n)))
                elif re.match(r"^[a-zA-Z]+\.$", tok):
                    # Reverse letter-as-numeral tokens (c. misread for l.=17 on 1782-01-25 s251.L05; i., k., o., s., v., ij. in 1756-09-09);
                    # digits fold to empty in docs/_replay.py, so emit empty string to keep alignment exact.
                    units.append((tok, ""))
                else:
                    units.append((tok, None))
        out.append((doc_id, [units]))
    return out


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
    return {k: " ".join(v) for k, v in out.items()}


if __name__ == "__main__":
    for doc_id, words in mechanical():
        s = "".join("#" if v is None else v for w in words for _, v in w)
        print(f"{doc_id}: {len(s)} chars")
