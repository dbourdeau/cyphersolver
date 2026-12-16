"""Adapter for docs/_replay.py: arroyo1865 (CEHM-Carso Fondo VII-3, VII-3.2.106.1, #1467).

Mechanically extracts all 77 proposed positions (plus verso continuations)
from full-page transcriptions (including all decoy words) by pure nearest-neighbor
(row, x_center) matching within |dx| <= 90 px, with zero hard-coded cell indices.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription_p01.tsv, transcription_p02.tsv, transcription_p03.tsv, transcription_p04.tsv, transcription_p05.tsv",
    "reading": "reading_no3_dup.md, reading_no3_orig.md, reading_no4.md",
}


def _load_tsv(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def _extract_page(page, slots, page_rows, max_dx=90.0):
    pairs = []
    for si, s in enumerate(slots):
        r, cx = int(s["row"]), float(s["x_center"])
        for ci, c in enumerate(page_rows):
            if int(c["row"]) == r:
                ccx = (int(c["x_start"]) + int(c["x_end"])) / 2.0
                dx = abs(ccx - cx)
                if dx <= max_dx:
                    pairs.append((dx, si, ci))
    pairs.sort()
    used_s, used_c, assigned = set(), set(), {}
    for dx, si, ci in pairs:
        if si not in used_s and ci not in used_c:
            used_s.add(si)
            used_c.add(ci)
            assigned[si] = page_rows[ci]["raw_text"]
    words = []
    for si, s in enumerate(slots):
        unit = f"{page}_S{int(s['slot']):02d}_R{int(s['row']):02d}"
        words.append([(unit, assigned.get(si))])
    return words


def mechanical():
    key = _load_tsv("key.tsv")
    p01 = _load_tsv("transcription_p01.tsv")
    p02 = _load_tsv("transcription_p02.tsv")
    p03 = _load_tsv("transcription_p03.tsv")
    p04 = _load_tsv("transcription_p04.tsv")
    p05 = _load_tsv("transcription_p05.tsv")

    return [
        ("no3_dup", _extract_page("p01", key, p01) + _extract_page("p02", key[:7], p02)),
        ("no3_orig", _extract_page("p03", key, p03) + _extract_page("p04", key[:5], p04)),
        ("no4", _extract_page("p05", key[:63], p05)),
    ]


def reading():
    result = {}
    for doc in ("no3_dup", "no3_orig", "no4"):
        with open(os.path.join(HERE, f"reading_{doc}.md"), encoding="utf-8") as f:
            result[doc] = f.read().split("## Reading\n", 1)[1].split("\n## ", 1)[0].strip()
    return result
