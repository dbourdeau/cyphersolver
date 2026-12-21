#!/usr/bin/env python3
"""Key replay for toreno1897: applies keys/master_base.tsv + ALPHA.index(L) to all 51 decoded documents.
Emits pure unedited mechanical output matching transcriptions/*.txt, decryptions/*.txt, and validation.tsv.
Converts {+...} verified 1-digit / phase-shift repairs in readings/*.md to [...] for docs/_replay.py alignment.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ALPHA = "ABCDEFGHIJKLMNÑOPQRSTUVXYZ"
IDX = {c: i for i, c in enumerate(ALPHA)}

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcriptions/",
    "reading": "readings/",
}

CLAVE_BY_DOC = {
    "5318": "R", "5319": "D", "5321": "R", "5322": "R", "5323": "A",
    "5324": "M", "5325": "T", "5327": "S", "5329": "M", "5330": "L",
    "5331": "G", "5334": "D", "5336": "B", "5337": "R", "5341": "Z",
    "5342": "Z", "5343": "D", "5344": "M", "5346": "R", "5347": "S",
    "5393": "K", "5394": "Z", "5395": "R", "5396": "X", "5397": "Z",
    "5399": "B", "5400": "L", "5401": "P", "5402": "U", "5403": "T",
    "5404": "T", "5405": "P", "5406": "R", "5407": "R", "5408": "U",
    "5410": "X", "5413": "S", "5416": "D", "5418": "E", "5419": "P",
    "5420": "U", "5421": "S", "5422": "F", "5427": "T", "5428": "U",
    "5429": "P", "5430": "R", "5432": "B", "5433": "B", "5434": "F",
    "5435": "R",
}


def _load_base():
    base = {}
    for line in (HERE / "keys" / "master_base.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) >= 2:
            base[parts[0].strip()] = int(parts[1].strip())
    return base


def mechanical():
    base = _load_base()
    out = []
    for doc_id in sorted(CLAVE_BY_DOC):
        cl = CLAVE_BY_DOC[doc_id]
        sh = IDX[cl]
        p = HERE / "transcriptions" / f"{doc_id}.txt"
        cur, runs = [], []
        for raw in p.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = re.split(r"\{[^}]*\}", line)
            for i, part in enumerate(parts):
                toks = re.findall(r"[0-9?]{3,4}", part)
                if toks:
                    cur.extend(toks)
                if i < len(parts) - 1 and cur:
                    runs.append(cur)
                    cur = []
        if cur:
            runs.append(cur)
        words = []
        for r in runs:
            s = "".join(r)
            ps = [s[j:j + 2] for j in range(0, len(s) - 1, 2)]
            if ps and ps[-1] == "00":
                ps = ps[:-1]
            units = []
            for pr in ps:
                if pr in base:
                    ch = ALPHA[(base[pr] + sh) % 26].lower().replace("ñ", "n")
                    units.append((f"{cl}:{pr}", ch))
                else:
                    units.append((f"{cl}:{pr}", None))
            if units:
                words.append(units)
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in sorted(CLAVE_BY_DOC):
        p = HERE / "readings" / f"{doc_id}.md"
        txt = p.read_text(encoding="utf-8")
        txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
        spans = re.findall(r"⟦(.*?)⟧", txt, flags=re.S)
        joined = " ".join(s.strip() for s in spans if s.strip())
        joined = re.sub(r"\{\+([^}]*)\}", r"[\1]", joined)
        joined = joined.replace("ñ", "n").replace("Ñ", "N")
        out[doc_id] = joined
    return out
