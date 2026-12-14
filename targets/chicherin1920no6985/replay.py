"""Reassemble and replay catalogue 6700 without the Soviet printed edition."""
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
DOCUMENT = "6700"
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt",
           "reading": "evidence/adapter-spans.tsv"}


def rows(name):
    with (EVIDENCE / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def text(path):
    return (HERE / path).read_text(encoding="utf-8").strip()


@lru_cache(maxsize=1)
def verified():
    key = json.loads(text("key.json"))
    ranks = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(ranks) == 26 and sorted(ranks) == list(range(26))
    manuscript = rows("first-rows.tsv")
    assert manuscript == rows("rechecked-rows.tsv")
    assert Counter(r["pdf_page"] for r in manuscript) == {"128": 17, "129": 19}
    wire_parts, group_ledger = [], []
    cursor = 0
    for record in manuscript:
        for group_number, group in enumerate(record["groups"].split(), 1):
            group_ledger.append((record["pdf_page"], record["row"], str(group_number), group,
                                 str(cursor + 1), str(cursor + len(group))))
            wire_parts.append(group)
            cursor += len(group)
    assert group_ledger == [tuple(r.values()) for r in rows("groups.tsv")]
    assert Counter(map(len, wire_parts)) == {5: 174, 4: 1} and wire_parts[-1] == "ERVF"
    assert Counter(r[0] for r in group_ledger) == {"128": 84, "129": 91}
    assert {page: sum(len(r[3]) for r in group_ledger if r[0] == page)
            for page in ("128", "129")} == {"128": 420, "129": 454}
    wire = "".join(wire_parts)
    assert len(wire) == 874 and wire == text(key["input"])
    assert [i for i, letter in enumerate(wire, 1) if letter == "?"] == [773]
    assert ("129", "15", "1", "ON?SO", "771", "775") in group_ledger

    order = sorted(range(len(wire)), key=lambda i: (ranks[i % len(ranks)], i))
    from_wire = [0] * len(wire)
    for j, position in enumerate(order):
        from_wire[position] = j + 1
    projection = "".join(wire[j - 1] for j in from_wire)
    assert projection == text("decryption.txt")
    assert "".join(projection[i] for i in order) == wire
    assert order[772] == 857 and projection[852:858] == "IKCII?"

    for stem, denominator in (("screen", 48), ("deep", 40)):
        with (HERE / "recovery" / (stem + ".tsv")).open(encoding="ascii", newline="") as source:
            trials = list(csv.reader(source, delimiter="\t"))
        assert len(trials) == denominator
        selected, = (row for row in trials if row[0] == key["fit_label"] and row[1:3] == ["0", "26"])
        assert selected[3:] == ["1.33444", ",".join(map(str, ranks)), projection]
    assert text("recovery/recorded-control.tsv").split() == [
        "6700", "6700ink", "874", "874", "26", "1.3344353067639894", "-0.236688"
    ]

    pointer = 0
    for span in rows("literal-spans.tsv"):
        start, end = int(span["start"]) - 1, int(span["end"])
        assert start == pointer and projection[start:end] == span["projection"]
        pointer = end
    assert pointer == len(projection)

    examples = []
    pointer = 0
    for span in rows("adapter-spans.tsv"):
        start, end = int(span["start"]) - 1, int(span["end"])
        assert start == pointer and end > start
        pointer = end
        if span["class"] == "exact":
            assert projection[start:end] == span["reading"]
            examples.append((start, end, span["reading"]))
        else:
            assert span["class"] == "withheld" and not span["reading"]
    assert pointer == len(projection) and len(examples) == 10
    return projection, from_wire, examples


def mechanical():
    projection, from_wire, examples = verified()
    return [(f"{DOCUMENT}:{start + 1}", [[(from_wire[i], projection[i]) for i in range(start, end)]])
            for start, end, _ in examples]


def reading():
    _, _, examples = verified()
    return {f"{DOCUMENT}:{start + 1}": word for start, _, word in examples}


if __name__ == "__main__":
    verified()
    print("Both image row ledgers agree. 175 groups, 874 positions, one mask.")
    print("Width 26 projects and inverts all positions. Wire 773 maps to projection 858.")
    print("Both saved search winners, 19 frozen projection spans and ten literal adapter samples agree.")
