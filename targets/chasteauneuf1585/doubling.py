"""Compare paired ticks with the slip on both leaves, without using the key."""
from collections import Counter
import re
import sys
from pathlib import Path

from compare_block import SLIP
from compare_line2 import read_rows


def ledger():
    for prefix, table, gloss in [
        ("F", "foot.tsv", read_rows("foot.tsv", "slip")),
        ("", "ciphertext.tsv", dict(enumerate((s.split() for s in SLIP.strip().splitlines()), 1))),
    ]:
        for line, labels in read_rows(table, "labels").items():
            for i, (label, token) in enumerate(zip(labels, gloss[line], strict=True), 1):
                yield f"{prefix}{line}.{i}", label, token


def main():
    data = list(ledger())
    assert len(data) == 281
    controls = []
    for ref, label, token in data:
        if not label.endswith("″"):
            continue
        unmarked = [(r, t) for r, k, t in data if k == label[:-1]]
        counts = Counter(t for r, t in unmarked)
        base = counts.most_common(1)[0][0]
        assert len(base) == 1 and counts[base] * 2 > len(unmarked)
        print(ref, label, token, dict(counts), [r for r, t in unmarked if t != base])
        if ref != "1.20":
            controls.append(token == base * 2)
        else:
            prediction = base * 2
    assert controls == [True] * 6
    print("1.20 prediction", prediction)
    for ref, label, token in data:
        if len(token) == 2 and token[0] == token[1] and not label.endswith("″"):
            print("unmarked double", ref, label, token)
    if len(sys.argv) == 2:
        from letter_context import texts
        for text, boundaries in texts(Path(sys.argv[1])):
            for pattern in ("chosequeiay", "chosequeieleuray", "ayasseuree", "ayasseure"):
                hits = [text[m.start():m.end()+20] for m in re.finditer(pattern, text)
                        if boundaries[m.start()] and boundaries[m.end()]]
                print(pattern, hits)


if __name__ == "__main__":
    main()
