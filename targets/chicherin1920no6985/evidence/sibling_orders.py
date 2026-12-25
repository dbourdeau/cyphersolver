"""Try the column orders saved in the other target folders on dispatch 6985. Run: python3 -IB evidence/sibling_orders.py

Reads every list in targets/*191*, *192* key files that is a complete column order, and applies it to ciphertext.txt as it stands,
inverted, reversed, and both. The score is the share of four-letter groups that also occur in the decryption files of the
other folders. Made 24 December 2026, after the reading. The numbers move as folders are added.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
FOLDERS = sorted(p for p in HERE.parent.iterdir() if re.search(r"19[12]\d", p.name) and p != HERE)


def orders(item):
    if isinstance(item, dict):
        for value in item.values():
            yield from orders(value)
    elif isinstance(item, list):
        if len(item) > 7 and all(type(x) is int for x in item) and sorted(item) == list(range(min(item), min(item) + len(item))) \
                and min(item) in (0, 1):
            yield [x - min(item) for x in item]
        else:
            for value in item:
                yield from orders(value)


def apply(rank, wire):
    out = [""] * len(wire)
    for letter, place in zip(wire, sorted(range(len(wire)), key=lambda i: (rank[i % len(rank)], i))):
        out[place] = letter
    return "".join(out)


def main():
    wire = (HERE / "ciphertext.txt").read_text(encoding="utf-8").strip()
    own = json.loads((HERE / "key.json").read_text(encoding="utf-8"))["wire_block_for_each_plain_column_zero_based"]
    grams = set()
    for folder in FOLDERS:
        for path in folder.glob("decryption*.txt"):
            text = re.sub("[^A-Z]", "", path.read_text(encoding="utf-8", errors="ignore").upper())
            grams |= {text[i:i + 4] for i in range(len(text) - 3)}

    def score(text):
        return sum(text[i:i + 4] in grams for i in range(len(text) - 3)) / (len(text) - 3)

    files, count, same, best = set(), 0, 0, (0, "")
    for folder in FOLDERS:
        for path in sorted(folder.rglob("key*.json")):
            try:
                found = list(orders(json.loads(path.read_text(encoding="utf-8"))))
            except ValueError:
                continue
            for rank in found:
                files.add(path)
                count += 1
                inverse = [rank.index(i) for i in range(len(rank))]
                for form in (rank, rank[::-1], inverse, inverse[::-1]):
                    same += form == own
                    best = max(best, (score(apply(form, wire)), path.parent.name))
    print(f"{count} orders in {len(files)} key files, {same} equal to the order of 6985.")
    print(f"Score: own order {score(apply(own, wire)):.3f}, best other order {best[0]:.3f} ({best[1]}), "
          f"ciphertext as sent {score(wire):.3f}.")


if __name__ == "__main__":
    main()
