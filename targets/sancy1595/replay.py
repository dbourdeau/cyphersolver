"""Mechanical replay adapter for sancy1595 (BnF Francais 7126, ff. 85r-86v).

Maps all 65 bare interspersed cipher passages on ff. 85r-86r directly against key.tsv
(BnF Francais 7131, f. 241r and cleaned copy f. 259r, Cryptiana nos. 15 and 26).
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

PASSAGES = [
    ("P01", ["85r-11"]),
    ("P02", ["85r-12a"]),
    ("P03", ["85r-12b"]),
    ("P04", ["85r-13a"]),
    ("P05", ["85r-13b"]),
    ("P06", ["85r-13c"]),
    ("P07", ["85r-14a"]),
    ("P08", ["85r-14b"]),
    ("P09", ["85r-15a"]),
    ("P10", ["85r-15b"]),
    ("P11", ["85r-16"]),
    ("P12", ["85r-17"]),
    ("P13", ["85r-18"]),
    ("P14", ["85r-24"]),
    ("P15", ["85r-25"]),
    ("P16", ["85r-26"]),
    ("P17", ["85r-27"]),
    ("P18", ["85r-33"]),
    ("P19", ["85v-05a"]),
    ("P20", ["85v-05b"]),
    ("P21", ["85v-08a"]),
    ("P22", ["85v-08b"]),
    ("P23", ["85v-09"]),
    ("P24", ["85v-10"]),
    ("P25", ["85v-11"]),
    ("P26", ["85v-12"]),
    ("P27", ["85v-13a"]),
    ("P28", ["85v-13b"]),
    ("P29", ["85v-16"]),
    ("P30", ["85v-17"]),
    ("P31", ["85v-19a"]),
    ("P32", ["85v-19b"]),
    ("P33", ["85v-20"]),
    ("P34", ["85v-31"]),
    ("P35", ["85v-32a"]),
    ("P36", ["85v-32b"]),
    ("P37", ["85v-35a"]),
    ("P38", ["85v-35b"]),
    ("P39", ["85v-36"]),
    ("P40", ["86r-01"]),
    ("P41", ["86r-03"]),
    ("P42", ["86r-04a"]),
    ("P43", ["86r-04b"]),
    ("P44", ["86r-05a"]),
    ("P45", ["86r-05b"]),
    ("P46", ["86r-06"]),
    ("P47", ["86r-08a"]),
    ("P48", ["86r-08b"]),
    ("P49", ["86r-08c"]),
    ("P50", ["86r-10"]),
    ("P51", ["86r-13"]),
    ("P52", ["86r-14"]),
    ("P53", ["86r-15"]),
    ("P54", ["86r-16a"]),
    ("P55", ["86r-16b"]),
    ("P56", ["86r-17"]),
    ("P57", ["86r-18"]),
    ("P58", ["86r-19a"]),
    ("P59", ["86r-19b"]),
    ("P60", ["86r-19c"]),
    ("P61", ["86r-20a"]),
    ("P62", ["86r-20b"]),
    ("P63", ["86r-20c"]),
    ("P64", ["86r-23a"]),
    ("P65", ["86r-23b"]),
]


def load_key():
    mp = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            mp[sign] = None if val == "?" else val.lower()
    return mp


def load_lines():
    out = {}
    for raw in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        lbl, body = s.split("\t", 1)
        out[lbl.strip()] = body.strip().split()
    return out


def mechanical():
    mp = load_key()
    lines = load_lines()
    for pid, lids in PASSAGES:
        toks = []
        for lid in lids:
            toks.extend(lines[lid])
        pairs = [(t, mp[t]) for t in toks]
        yield pid, [pairs]


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    if "\n---\n" in text:
        text = text.split("\n---\n", 1)[1]
    spans = [re.sub(r"\s+", " ", sp).strip() for sp in re.findall(r"⟦(.*?)⟧", text, flags=re.S)]
    assert len(spans) == len(PASSAGES), f"Expected {len(PASSAGES)} cipher passages, got {len(spans)}"
    return {pid: sp for (pid, _), sp in zip(PASSAGES, spans)}


if __name__ == "__main__":
    n_toks = sum(len(w) for _, words in mechanical() for w in words)
    r = reading()
    print(f"Prepared {len(r)} passages ({n_toks} cipher tokens).")
