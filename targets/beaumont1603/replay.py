"""Mechanical replay adapter for beaumont1603 (BnF Francais 7131, f. 256r).

Groups contiguous cipher segments (separated only by clear-text interruptions in the manuscript)
into 7 passages and executes the key sheet's two control signs mechanically: 4_x doubles the
preceding sign, and pi_c cancels the preceding sign.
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
    ("P01", ["256r-04", "256r-05a"]),
    ("P02", ["256r-05b", "256r-06a"]),
    ("P03", ["256r-06b", "256r-07"]),
    ("P04", ["256r-08", "256r-09"]),
    ("P05", ["256r-10"]),
    ("P06", ["256r-11", "256r-12", "256r-13", "256r-14a"]),
    ("P07", ["256r-14b", "256r-15", "256r-16", "256r-17"]),
]


def load_key():
    mp = {}
    kinds = {}
    with (HERE / "key.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            sign = row["sign"].strip()
            val = row["value"].strip()
            kind = row["kind"].strip()
            kinds[sign] = kind
            if kind == "open" or val == "?":
                mp[sign] = None
            elif kind == "control":
                mp[sign] = val
            else:
                mp[sign] = val.lower()
    return mp, kinds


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
    mp, kinds = load_key()
    lines = load_lines()
    for pid, lids in PASSAGES:
        toks = []
        for lid in lids:
            toks.extend(lines[lid])
        pairs = []
        i = 0
        while i < len(toks):
            t = toks[i]
            if i + 1 < len(toks) and mp[toks[i + 1]] == "@CANCEL":
                pairs.append((t, ""))
                pairs.append((toks[i + 1], ""))
                i += 2
                continue
            if mp[t] == "@DBL":
                prev_val = pairs[-1][1] if pairs else ""
                pairs.append((t, prev_val))
            else:
                pairs.append((t, mp[t]))
            i += 1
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
