"""Adapter for docs/_replay.py: CENTAURO transposition on the three bare telegrams."""
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription/vargas_1921-03-14.txt, transcription/gaxiola_no382_1921-03-21.txt, transcription/gaxiola_no1_1921-04-02.txt",
    "reading": "reading/vargas_1921-03-14.md, reading/gaxiola_no382_1921-03-21.md, reading/gaxiola_no1_1921-04-02.md",
}


def mechanical():
    order = decode.load_order()
    out = []
    for doc_id, tr_rel, _, pad_x in decode.DOCS:
        groups = decode.load_groups(HERE / tr_rel)
        stream = "".join(decode.decode_centauro(groups, order))
        body = stream[:-pad_x] if pad_x else stream
        # Emit each decoded character as a cipher unit; missing '?' becomes None (open slot)
        units = [[(f"{doc_id}:{i}", None if ch == "?" else ch.lower())] for i, ch in enumerate(body)]
        out.append((doc_id, units))
    return out


def reading():
    res = {}
    for doc_id, _, _, _ in decode.DOCS:
        raw = (HERE / "reading" / f"{doc_id}.md").read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if not l.lstrip().startswith("#")]
        txt = "\n".join(lines)
        txt = re.sub(r"\{[^}]*\}", " ", txt)
        res[doc_id] = txt
    return res
