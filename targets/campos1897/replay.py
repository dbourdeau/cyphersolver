#!/usr/bin/env python3
"""Key replay for campos1897: applies key.tsv (28 codes, 17=ñ) to all 7 Campos-Gamundi telegrams."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcriptions/",
    "reading": "readings/",
}
DOC_IDS = ["5320", "5328", "5332", "5333", "5335", "5414", "5431"]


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
                toks = re.findall(r"[0-9]+", part)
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
                if val in (".", ","):
                    continue
                if val is None:
                    units.append((t, None))
                else:
                    units.append((t, val.replace("ñ", "n")))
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
        joined = joined.replace("ñ", "n").replace("Ñ", "N")
        out[doc_id] = joined
    return out
