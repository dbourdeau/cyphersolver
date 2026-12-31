"""Mechanical replay adapter for bongars1594 (BnF Francais 7131, ff. 583r-583v).

Groups contiguous cipher segments (separated only by clear-text interruptions in the manuscript)
into 44 passages. Declares POLYPHONY = {"60": ["le roy"]} directly from the contemporary key sheet
f. 247r ('Le Roy - 41. 60.', alongside syllabary 'di = 60').
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {"60": ["le roy"]}
SOURCES = {
    "key": "key.tsv",
    "transcription": "transcription.txt",
    "reading": "reading.md",
}

PASSAGES = [
    ("P01", ["583r-01"]),
    ("P02", ["583r-02"]),
    ("P03", ["583r-03"]),
    ("P04", ["583r-05"]),
    ("P05", ["583r-06a"]),
    ("P06", ["583r-06b"]),
    ("P07", ["583r-07a"]),
    ("P08", ["583r-07b"]),
    ("P09", ["583r-07c", "583r-08"]),
    ("P10", ["583r-09"]),
    ("P11", ["583r-10"]),
    ("P12", ["583r-11"]),
    ("P13", ["583r-12"]),
    ("P14", ["583r-13"]),
    ("P15", ["583r-14"]),
    ("P16", ["583r-15a"]),
    ("P17", ["583r-15b"]),
    ("P18", ["583r-17a"]),
    ("P19", ["583r-17b", "583r-18a"]),
    ("P20", ["583r-18b"]),
    ("P21", ["583r-19"]),
    ("P22", ["583r-22a"]),
    ("P23", ["583r-22b"]),
    ("P24", ["583r-25"]),
    ("P25", ["583r-26"]),
    ("P26", ["583r-27"]),
    ("P27", ["583r-28"]),
    ("P28", ["583r-29"]),
    ("P29", ["583r-30"]),
    ("P30", ["583r-35"]),
    ("P31", ["583r-36"]),
    ("P32", ["583r-37"]),
    ("P33", ["583r-38"]),
    ("P34", ["583v-01"]),
    ("P35", ["583v-02"]),
    ("P36", ["583v-08"]),
    ("P37", ["583v-09"]),
    ("P38", ["583v-10a"]),
    ("P39", ["583v-10b"]),
    ("P40", ["583v-11"]),
    ("P41", ["583v-15"]),
    ("P42", ["583v-18a"]),
    ("P43", ["583v-18b"]),
    ("P44", ["583v-PS2"]),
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
