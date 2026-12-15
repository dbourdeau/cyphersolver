"""Replay the documented archival reading using Python 3 and local text files."""
import csv
import hashlib
import re
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def lines(filename):
    return (ROOT / filename).read_text(encoding="utf-8").splitlines()

def numeric(token):
    return re.fullmatch(r"(\d+)\??", token)

def groups(line):
    return [int(m.group(1)) for token in line.split() if (m := numeric(token))]

def decode(line, mapping):
    parts = []
    clear = []
    for word in line.split():
        match = numeric(word)
        if match:
            if clear:
                parts.append(" «" + " ".join(clear) + "» ")
                clear.clear()
            group = int(match.group(1))
            value = mapping.get(group)
            if value is None:
                parts.append(f"[{group}]")
            elif group >= 100 and group < 2000:
                parts.append(f"[{value}]")
            else:
                parts.append(value)
        elif word != "|":
            clear.append(word)
    if clear:
        parts.append(" «" + " ".join(clear) + "»")
    return "".join(parts)

def main():
    for line in lines("FREEZE.sha256"):
        digest, name = line.split()
        actual = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        assert digest == actual, f"Changed frozen input: {name}"
    snapshot = runpy.run_path(str(ROOT / "TABLE_FROZEN.txt"))
    original = {**snapshot["TABLE"], **snapshot["SMALL"], **snapshot["CODES"]}
    with (ROOT / "KEY-ADDITIONS.tsv").open(encoding="utf-8") as f:
        extra = {int(row["group"]): row["entry"] for row in csv.DictReader(f, delimiter="\t")}
    complete = {**original, **extra}
    frozen = dict(row.split(" ", 1) for row in lines("BLIND.txt"))
    extension = dict(row.split(" ", 1) for row in lines("AFTER_CLEAR.txt"))
    second = [groups(line.partition(":")[2]) for line in lines("SECOND_READER.txt") if not line.startswith("transitional")]
    first = [groups(frozen[f"305L-{i:02}"]) for i in range(1,6)]
    discrepancies = []
    for row, (a,b) in enumerate(zip(first,second),start=1):
        assert len(a) == len(b)
        for position,(x,y) in enumerate(zip(a,b),start=1):
            if x != y:
                discrepancies.append((row,position,x,y))
    assert len(second) == len(first) == 5
    assert sum(map(len, first)) == 69
    assert discrepancies == [(4,6,75,73),(5,13,53,33)]
    bridge = first[3][-4:] + first[4][:4]
    assert bridge == second[3][-4:] + second[4][:4] == [64,60,50,61,58,60,44,73]
    assert "".join(original[n] for n in bridge) == "polonois"
    assert groups(frozen["305L-06"])[6:9] == [535,587,34]
    assert groups(extension["305R-12"])[-2:] + groups(extension["305R-13"])[:1] == [409,587,33]
    assert groups(frozen["305L-14"])[-4:] == [374,13,33,72]
    frozen_count = sum(len(groups(s)) for s in frozen.values())
    rest_count = sum(len(groups(s)) for s in extension.values())
    print(f"{frozen_count} frozen groups; {rest_count} copied after the office parallel was seen; {frozen_count + rest_count} active groups.")
    print("Independent digit agreement: 67/69. Both give POLONOIS at all eight positions.")
    for title, mapping, source in [("First replay",original,frozen),("Collated reading",complete,{**frozen,**extension})]:
        print("\n"+title)
        for label, line in source.items():
            if title == "Collated reading" and label in ("305L-04","305L-05"):
                words = line.split()
                if label == "305L-04":
                    words[5] = "73"
                else:
                    words[12] = "33"
                line = " ".join(words)
            print(label, decode(line, mapping))
if __name__ == "__main__":
    main()
