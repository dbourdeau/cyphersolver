"""Compare numeral contexts across Hautefort's two hands without the prose readings."""
from collections import Counter
import csv
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
KEYS = [json.loads((BASE / name).read_text(encoding="utf8"))
        for name in ("key_hand1_v3.json", "key_hand2.json")]


def streams():
    for folder in sorted(BASE.glob("f*/lines.tsv")):
        hand = int(folder.parent.name.startswith("f2"))
        with folder.open(encoding="utf8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                for i, sign in enumerate(row["signs"].split(), 1):
                    if sign != "/":
                        yield hand, (folder.parent.name, row["line"], i), sign


def literal(seq, hand):
    values = []
    for sign in seq:
        v = KEYS[hand].get(sign, "?")
        values.append(v if len(v) == 1 and not (sign.isdigit() and len(sign) > 1) else "?")
    return "".join(values)


def main():
    pages = {}
    counts = [Counter(), Counter()]
    for hand, loc, sign in streams():
        pages.setdefault((hand, loc[0]), []).append((loc, sign))
        if sign.isdigit() and len(sign) == 2:
            counts[hand][sign] += 1
    print(counts)
    for (hand, page), data in pages.items():
        seq = [s for _, s in data]
        for i, (loc, code) in enumerate(data):
            if code == "z" and seq[i:i+2] == ["z", "z"]:
                print("z z", loc)
            if code not in counts[hand]:
                continue
            if code == "13":
                print(code, loc, seq[max(0,i-3):i+5])
            if i < 4 or i+2 >= len(seq):
                continue
            left, right = literal(seq[i-4:i], hand), seq[i+1:i+3]
            if "?" in left:
                continue
            for (other, name), witness in pages.items():
                if other == hand:
                    continue
                signs = [s for _, s in witness]
                text = literal(signs, other)
                for start in range(4, len(signs)-2):
                    if text[start-4:start] != left:
                        continue
                    for end in range(start+1, min(start+9, len(signs)-1)):
                        if signs[end:end+2] == right and "?" not in text[start:end]:
                            print(loc, code, left, right, witness[start][0],
                                  signs[start:end], text[start:end])


if __name__ == "__main__":
    main()
