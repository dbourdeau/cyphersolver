"""Adapter for docs/_replay.py: HIJODEPUTA transposition on Gaxiola nos. 2-4 (two-copy consensus)."""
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
    "transcription": "transcription/no2_tx1_p12.txt, transcription/no2_tx2_p05.txt, transcription/no3_tx1_p03.txt, transcription/no3_tx2_p16.txt, transcription/no4_tx1_p07.txt, transcription/no4_tx2_p08.txt",
    "reading": "reading/no2_1921-04-02.md, reading/no3_1921-04-02.md, reading/no4_1921-04-02.md",
}


def mechanical():
    order = decode.load_order()
    out = []
    for doc_id, f1, f2, _, pad_x, pick_tx2 in decode.DOCS:
        s1 = "".join(decode.decode_hijodeputa(decode.load_groups(HERE / f1), order))
        s2 = "".join(decode.decode_hijodeputa(decode.load_groups(HERE / f2), order))
        cons, _ = decode.combine(s1, s2, pick_tx2)
        body = cons[:-pad_x] if pad_x else cons
        units = [[(f"{doc_id}:{i}", None if ch == "?" else ch.lower())] for i, ch in enumerate(body)]
        out.append((doc_id, units))
    return out


def reading():
    res = {}
    for doc_id, _, _, _, _, _ in decode.DOCS:
        raw = (HERE / "reading" / f"{doc_id}.md").read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if not l.lstrip().startswith("#")]
        txt = "\n".join(lines)
        txt = re.sub(r"\{[^}]*\}", " ", txt)
        res[doc_id] = txt
    return res
