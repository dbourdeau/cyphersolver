"""Mechanical replay adapter for villeroy1604 (BnF Francais 7129, ff. 268r-268v).

Executes the key sheet's active control signs mechanically across the single 13-line bare cipher
block (268r-01 through 268v-05): doublers (DBL1, DBL3) repeat the preceding sign's value,
cancellers (7_cross, F_cross, phi) annul the preceding sign, and nulls (7, null_8) drop cleanly.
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
    ("268r", ["268r-01", "268r-02", "268r-03", "268r-04", "268r-05", "268r-06", "268r-07", "268r-08"]),
    ("268v", ["268v-01", "268v-02", "268v-03", "268v-04", "268v-05"]),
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
            if kind == "null" or val == "-":
                mp[sign] = ""
            elif kind == "control":
                mp[sign] = val
            elif val == "?":
                mp[sign] = None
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
    mp, _ = load_key()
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
                prev_val = ""
                for _, pv in reversed(pairs):
                    if pv:
                        prev_val = pv
                        break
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
