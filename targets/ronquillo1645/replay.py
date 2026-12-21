#!/usr/bin/env python3
"""Key replay for ronquillo1645 (#6184): applies externally witnessed K1 key.tsv to transcriptions/6184.txt."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {"m": ["u", "y"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcriptions/",
    "reading": "readings/",
}
DOC_IDS = ["6184"]


def _load_key():
    mp = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 2:
            mp[parts[0].strip()] = parts[1].strip()
    return mp


def mechanical():
    mp = _load_key()
    out = []
    for doc_id in DOC_IDS:
        p = HERE / "transcriptions" / f"{doc_id}.txt"
        cur, runs = [], []
        for raw in p.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = re.split(r"\{[^}]*\}", line)
            for i, part in enumerate(parts):
                toks = [t for t in part.split() if t]
                if toks:
                    cur.extend(toks)
                if i < len(parts) - 1 and cur:
                    runs.append(cur)
                    cur = []
        if cur:
            runs.append(cur)
        words = []
        for r in runs:
            units = []
            for t in r:
                val = mp.get(t)
                if val is None:
                    units.append((t, None))
                else:
                    units.append((t, val))
            if units:
                words.append(units)
        out.append((doc_id, words))
    return out


def reading():
    out = {}
    for doc_id in DOC_IDS:
        txt = (HERE / "readings" / f"{doc_id}.md").read_text(encoding="utf-8")
        txt = re.sub(r"<!--.*?-->", "", txt, flags=re.S)
        spans = re.findall(r"⟦(.*?)⟧", txt, flags=re.S)
        joined = " ".join(s.strip() for s in spans if s.strip())
        joined = re.sub(r"\{\+([^}]*)\}", r"[\1]", joined)
        out[doc_id] = joined
    return out
