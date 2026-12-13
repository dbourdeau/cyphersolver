"""Compare all 15 lines with the unmasked second pass, leaving the blind test alone."""
from pathlib import Path
import csv
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def main():
    old = [line.split()[1:] for line in (BASE / "f160/read2.txt").read_text().splitlines()
           if line.startswith("L")]
    with (HERE / "lines.tsv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == len(old) == 15
    replay = subprocess.check_output([sys.executable, BASE / "f161v/replay.py",
                                      "--folio", "f160v"], text=True)
    assert replay == (HERE / "decryption.tsv").read_text()
    prose = " ".join(r["reading"] for r in rows)
    assert prose + "\n" == (HERE / "reading_fr.txt").read_text()
    tokens = prose.split()
    holes = sum(w.startswith("[") for w in tokens)
    print(len(tokens) - holes, "of", len(tokens), "words,", holes, "holes")
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    phrase = rows[1]["signs"].split()[12:19]
    assert "".join(key[s] for s in phrase) == "ouidire"
    total = flagged = unchanged = 0
    for n, (earlier, row) in enumerate(zip(old, rows, strict=True), 1):
        assert int(row["line"]) == n
        current = row["signs"].split()
        total += sum(s not in ("/", "DEL") for s in current)
        # Compare in physical order, including divider marks. The three changes
        # in segmentation are explicit, so a repeated sign cannot shift a run.
        if n == 10:
            assert current[14] == "barredPair"
            earlier.insert(14, "(absent)")
        if n == 14:
            assert earlier[10:13] == ["!Q", "|", "!Q"]
            del earlier[11:13]
        if n == 12:
            # Pass 2 counted a divider here. No separate stroke on view 167.
            assert earlier[11] == "|"
            del earlier[11]
        diffs = []
        for j, (before, after) in enumerate(zip(earlier, current, strict=True), 1):
            same = before.lstrip("!").replace("|", "/") == after
            if before.startswith("!"):
                flagged += 1
                unchanged += same
            if not same:
                diffs.append(f"{j}:{before}>{after}")
        print(n, " ".join(diffs))
    assert (total, flagged, unchanged) == (387, 58, 48)
    profile = json.loads((BASE / "profile.json").read_text())
    entry = next(t for t in profile["outcome"]["texts"] if t["reading"] == "f160v/reading_fr.txt")
    assert (len(tokens), holes) == (entry["cipher_words"], entry["holes"])
    assert round((len(tokens) - holes) / len(tokens), 6) == entry["read_share"]
    print(total, "groups excluding dividers and cancellation")
    print(flagged, "aligned glossed groups,", unchanged, "unchanged")
    # Report the name without assigning anything to the preceding numeral.
    signs = rows[13]["signs"].split()
    name = signs[signs.index("15")+1:signs.index("/")]
    assert "".join(key[s] for s in name) == "dereuol"
    print(" ".join(name), "".join(key[s] for s in name))
    for s in name:
        print(s, "other rows", [r["line"] for r in rows if r["line"] != "14"
                                and s in r["signs"].split()])


if __name__ == "__main__":
    main()
