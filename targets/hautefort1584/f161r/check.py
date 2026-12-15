"""Check the restored text, reproduce pass 2 differences and compare the two hands."""
from pathlib import Path
import csv
import json
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def read(folder):
    with (BASE / folder / "lines.tsv").open(encoding="utf8") as f:
        return {int(r["line"]): r for r in csv.DictReader(f, delimiter="\t")}


def signs(rows, n):
    return rows[n]["signs"].split()


def main():
    old = [line.split()[1:] for line in (BASE / "f161/read2.txt").read_text().splitlines()
           if line.startswith("L")]
    rows = read("f161r")
    assert list(rows) == list(range(1, 15)) and len(old) == 14
    replay = subprocess.check_output([sys.executable, BASE / "f161v/replay.py",
                                      "--folio", "f161r"], text=True)
    assert replay == (HERE / "decryption.tsv").read_text()
    prose = " ".join(r["reading"] for r in rows.values())
    assert prose + "\n" == (HERE / "reading_fr.txt").read_text()
    assert re.findall("⟨(.*?)⟩", prose) == ["Je vous diray"]
    tokens = re.sub("⟨.*?⟩", "", prose).split()
    holes = sum(w.startswith("[") for w in tokens)
    print(len(tokens)-holes, "of", len(tokens), "cipher words,", holes, "holes")
    total = flagged = same = 0
    for n, earlier in enumerate(old, 1):
        current = signs(rows, n)
        total += sum(s not in ("/", "DEL") and not s.startswith("clear-") for s in current)
        if n == 1:
            assert earlier[8:10] == ["1", "z"]
            earlier[8:10] = ["1+z"]
        if n == 7:
            earlier.insert(18, "(crossed)")
            assert earlier[19:21] == ["z", "o"]
            earlier[19:21] = ["z+o"]
        if n == 8:
            assert earlier[17] == "|"
            earlier[17:18] = ["(clear)"] * 3
        if n == 3:
            # Pass 2 counted a divider here. No separate stroke on view 167.
            assert earlier[11] == "|"
            del earlier[11]
        diffs = []
        for j, (a, b) in enumerate(zip(earlier, current, strict=True), 1):
            match = a.lstrip("!").replace("|", "/") == b
            if a.startswith("!"):
                flagged += 1
                same += match
            if not match:
                diffs.append(f"{j}:{a}>{b}")
        if diffs:
            print(n, " ".join(diffs))
    print(total, "cipher groups,", flagged, "previously masked,", same, "same labels")
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    assert signs(rows, 7)[18:24] == ["DEL", "20", "9", "&", "O", "Q"]
    assert key["20"] == "nous"
    # The n in qu’en is also the start of the repeated nce sequence.
    opening = signs(rows, 10)[:5]
    assert opening[1:3] == signs(read("f158v"), 10)[2:4] == ["B", "L"]
    assert opening[2:] == signs(rows, 9)[12:15] == ["L", "z", "8"]
    assert "".join(key[s] for s in signs(rows, 9)[-2:] + opening) == "pasquence"
    assert rows[10]["reading"].startswith("qu’en ce cas ")
    first = signs(rows, 11)[10:18]
    assert "".join(key[s] for s in first) == "hairrien"
    other = json.loads((BASE / "key_hand2.json").read_text())
    line = signs(rows, 12)
    assert line[0] == "v"
    assert "in" + other["v"] + "".join(key[x] for x in line[1:7]) == "inquisition"
    assert "".join(key[x] for x in line[8:19]) == "orsitantest"
    profile = json.loads((BASE / "profile.json").read_text())
    entry = next(t for t in profile["outcome"]["texts"] if t.get("reading") == "f161r/reading_fr.txt")
    assert (len(tokens), holes) == (entry["cipher_words"], entry["holes"])
    assert (total, flagged, same) == (368, 45, 37)
    second = read("f208v")
    assert signs(rows, 3)[16] == "Q" and signs(second, 10)[5] == "8"
    assert signs(rows, 3)[17:22] == signs(second, 10)[6:11] == "L H Q O 8".split()
    assert signs(rows, 5)[23:27] == "S2 H ^ Q".split()
    assert signs(second, 11)[18:22] == "4 H ^! 8".split()
    for folder, n, j, l, r in (("f158v", 5, 27, 4, 1), ("f161r", 5, 26, 7, 1),
                               ("f161r-end", 24, 21, 6, 4)):
        seq = signs(read(folder), n)[j-1-l:j+r]
        assert seq[l] == "^"
        raw = "".join(key[s] for s in seq)
        print(folder, n, raw, "->", raw[:l] + "g" + raw[l+1:])


if __name__ == "__main__":
    main()
