"""Check code 14 and the wording of the clauses about Servain and Chastillon."""
import csv
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
key = json.loads((BASE / "key_hand1_v3.json").read_text())


def decode(seq):
    return "".join(key.get(sign, "?") for sign in seq)


soit = "S P ^ q".split()
hits = []
matches = []
sites = []
for path in sorted(BASE.glob("f1*/lines.tsv")):
    with path.open(encoding="utf8") as src:
        rows = list(csv.DictReader(src, delimiter="\t"))
    lines = {int(r["line"]): r["signs"].split() for r in rows}
    # Include matches across lines and inside longer words. Retain dividers.
    raw_signs = [(line, j, sign) for line, signs in lines.items()
                 for j, sign in enumerate(signs, 1)]
    for i, (line, pos, sign) in enumerate(raw_signs):
        if sign == "S" and [r[2] for r in raw_signs[i:i+4]] == soit:
            hits.append((path.parent.name, line, pos))
    if path.parent.name == "f160v-end":
        verso = lines[20][-4:] + lines[21][:1]
        assert verso == ["T", "X", "8", "k", "Q"]
        assert decode(verso) == "quele"
    if path.parent.name == "f160r":
        assert lines[10][3:6] == ["B", "k", "Q"]
        assert decode(lines[10][3:16]) == "queleautrecause"
        assert decode(lines[12][2:10]) == "sobsoner"
        assert decode(lines[12][-2:] + lines[13][:15]) == "nnesoitdelapartie"
        assert decode(lines[7][12:20]) == "delapartie"
    if path.parent.name == "f161r":
        assert decode(lines[8][1:11]) == "soubsonoit"
    if path.parent.name == "f161v":
        assert lines[9][7:13] == ["/", *soit, "/"]
    # Keep the row and original token index even after collapsing adjacent 1 and 4.
    seq = []
    for row in rows:
        for i, sign in enumerate(row["signs"].split(), 1):
            if sign == "4" and seq and seq[-1][1] == "1":
                seq[-1] = seq[-1][0], "1 4"
            else:
                seq.append((f"{path.parent.name}.{row['line']}.{i}", sign))
    for i, (site, sign) in enumerate(seq):
        if sign not in {"1 4", "14"}:
            continue
        sites.append(site)
        left = [s for _, s in seq[max(0, i-2):i]]
        right = [s for _, s in seq[i+1:i+5]]
        text = "".join(key.get(s, "?") for s in left + right)
        print(site, left, sign, right, text)
        if text == "seouir":
            matches.append(site)
    raw = subprocess.check_output([sys.executable, BASE / "f161v/replay.py",
                                   "--folio", path.parent.name], text=True)
    assert raw == (path.parent / "decryption.tsv").read_text()

assert hits == [("f158v", 3, 2), ("f160r", 13, 2), ("f161v", 4, 30), ("f161v", 9, 9)]
print("S P ^ q", hits)
assert len(sites) == 6 and matches == ["f158r.18.11", "f160r.14.10"]
proposal = subprocess.check_output([sys.executable, BASE / "f161v/replay.py",
                                    "--folio", "f160r", "--proposed"], text=True)
assert "queleroidendonoit" in proposal and "au[roi]parle[sieur]deplesis" in proposal
assert "seruainse[fait]ouir[qui?]lauoitgrand" in proposal
assert "[qui?]comba[tt?]e" in proposal  # 1 and 4 still give ba here
with (HERE / "lines.tsv").open(encoding="utf8") as src:
    words = " ".join(row["reading"] for row in csv.DictReader(src, delimiter="\t")).split()
assert words == (HERE / "reading_fr.txt").read_text().split()
entry = next(e for e in json.loads((BASE / "profile.json").read_text())["outcome"]["texts"]
             if e.get("reading") == "f160r/reading_fr.txt")
holes = sum("[" in w for w in words)
assert (len(words), holes) == (entry["cipher_words"], entry["holes"])
assert round(1 - holes/len(words), 3) == entry["read_share"]
print(len(words) - holes, "of", len(words), "unbracketed")
