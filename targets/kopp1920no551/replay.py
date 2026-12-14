"""Replay the fixed transposition, audit the physical positions and count the strict reading."""
from collections import Counter
import csv
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE / "frozen"
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.json",
    "transcription": "frozen/ink.txt",
    "reading": "frozen/positions.tsv and restorations.tsv",
}

def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def wire_to_plain(length, order):
    """Within each wire block, write down its ragged plaintext column."""
    width = len(order)
    return [position for column in sorted(range(width), key=order.__getitem__)
            for position in range(column, length, width)]

def decipher(wire, order):
    plain = [""] * len(wire)
    for index, position in enumerate(wire_to_plain(len(wire), order)):
        plain[position] = wire[index]
    return "".join(plain)

def group_cells():
    """Use the two blank pitches and retain the ambiguous terminal stroke."""
    cells = []
    blank_for_group = {(3, 5): 5, (4, 4): 1}
    for line_number, line in enumerate((FROZEN / "ink.txt").read_text().splitlines(), 1):
        for group_number, group in enumerate(line.split(), 1):
            blank = blank_for_group.get((line_number, group_number))
            letters = list(group)
            if blank:
                letters.insert(blank - 1, "?")
            for glyph_number, glyph in enumerate(letters, 1):
                origin = "ink"
                if glyph_number == blank:
                    origin = "typographic blank"
                elif glyph == "?":
                    origin = "unclear ink"
                elif (line_number, group_number) == (8, 5):
                    origin = "terminal stroke"
                cells.append((glyph, origin, f"{line_number}.{group_number}.{glyph_number}"))
    return cells

@lru_cache(maxsize=1)
def verified():
    key = json.loads((HERE / "key.json").read_text())
    width = key["width"]
    order = key["wire_block_for_each_plain_column_zero_based"]
    assert sorted(order) == list(range(width))
    cells = group_cells()
    ink = "".join(glyph for glyph, origin, _ in cells if origin != "typographic blank")
    anchor = "".join(glyph for glyph, _, _ in cells)
    for name, stream, length in (
        ("observed", ink, 369), ("observed-no-terminal", ink[:-1], 368),
        ("anchored", anchor, 371), ("anchored-no-terminal", anchor[:-1], 370),
    ):
        assert len(stream) == length and stream == (FROZEN / f"{name}.txt").read_text().strip()
    cells[305:305] = [("?", "fitted gap", "")] * 5
    wire = "".join(glyph for glyph, _, _ in cells)
    assert len(wire) == 376 and wire.count("?") == 11
    assert wire == (FROZEN / "recovery" / "streams" / "6897local.txt").read_text().strip()
    plain = decipher(wire, order)
    for original in (
        HERE / "decryption.txt", FROZEN / "trial_field6.txt", FROZEN / "recovery" / "fitted.txt"
    ):
        assert plain == "".join(original.read_text().split())

    positions = wire_to_plain(len(wire), order)
    assert "".join(plain[p] for p in positions) == wire
    plain_to_wire = [i for i, _ in sorted(enumerate(positions), key=lambda entry: entry[1])]
    fit = json.loads((FROZEN / "fit-record.json").read_text())
    assert fit["order"] == order and fit["stream"] == wire and fit["plaintext"] == plain
    assert fit["position_map"] == plain_to_wire

    slots = rows(FROZEN / "positions.tsv")
    cursor = 1
    expected = []
    for slot in slots:
        start, end = int(slot["start"]), int(slot["end"])
        assert cursor == start and plain[start-1:end] == slot["raw"]
        for pos in range(start, end + 1):
            wire_index = plain_to_wire[pos-1]
            glyph, origin, locus = cells[wire_index]
            expected.append((pos, wire_index+1, locus, origin, slot["class"],
                             slot["raw"], slot["reading"], glyph))
        cursor = end + 1
    assert cursor == 377
    projection = rows(FROZEN / "projection.tsv")
    assert [tuple(x.values()) for x in projection] == [tuple(map(str, x)) for x in expected]
    for check in rows(FROZEN / "IMAGE_CHECK.tsv"):
        cell = projection[int(check["plain_cell"])-1]
        assert check["fitted_wire_cell"] == cell["fitted_wire_cell"]
        assert check["ink_location"] == cell["observed_line_group_glyph"]
        assert check["frozen_value"] == cell["raw_cell"]

    edits = {row["plain_start"]: row["latin_editorial"] for row in rows(HERE / "restorations.tsv")}
    assert edits.keys() == {row["start"] for row in slots if row["class"] == "S"}
    counts = Counter(row["class"] for row in slots)
    assert counts == {"L": 33, "S": 20, "U": 5, "B": 5, "R": 4}
    profile = json.loads((HERE / "profile.json").read_text())
    entry, = profile["outcome"]["texts"]
    assert entry["cipher_words"] == 58 and entry["holes"] == 25
    assert abs(entry["read_share"] - 33 / 58) < 1e-6
    assert profile["outcome"]["fraction_read"] == entry["read_share"]
    return slots, edits, projection

def mechanical():
    slots, _, projection = verified()
    readings = []
    for slot in slots:
        if slot["class"] not in {"L", "S", "U"}:
            continue
        start, end = int(slot["start"]), int(slot["end"])
        units = [(row["fitted_wire_cell"], None if row["raw_cell"] == "?" else row["raw_cell"])
                 for row in projection[start-1:end]]
        readings.append((slot["start"], [units]))
    return readings

def reading():
    slots, edits, _ = verified()
    edition = {}
    for slot in slots:
        kind = slot["class"]
        start = slot["start"]
        if kind == "L":
            edition[start] = slot["raw"]
        elif kind == "S":
            edition[start] = f"[{edits[start]}]"
        elif kind == "U":
            edition[start] = "#" * len(slot["raw"])
    return edition

def recollated():
    """Project the later reading without altering the frozen discovery record."""
    key = json.loads((HERE / 'key.json').read_text())
    order = key['wire_block_for_each_plain_column_zero_based']
    old = (FROZEN / 'ink.txt').read_text()
    new = (HERE / 'ink-rechecked.txt').read_text()
    assert old.count("OOGKT") == 1 and old.replace("OOGKT", "OOQKT") == new
    assert "".join(new.split())[215] == "Q"
    wire = json.loads((FROZEN / 'fit-record.json').read_text())["stream"]
    assert wire[217]=="G" and wire_to_plain(376,order)[217]==264
    corrected = wire[:217] + 'Q' + wire[218:]
    plain = decipher(corrected,order)
    old_plain = decipher(wire,order)
    assert [i+1 for i,(a,b) in enumerate(zip(old_plain,plain)) if a!=b]==[265]
    assert plain[255:270]=='SHIF?OVALQSEIEY'
    assert "".join((HERE / "decryption-rechecked.txt").read_text().split())==plain
    assert "".join(plain[i] for i in wire_to_plain(376,order))==corrected
    assert any(r["class"]=="U" and r["start"]=="256" and r["end"]=="270" for r in rows(FROZEN/"positions.tsv"))

if __name__ == "__main__":
    _, _, cells = verified()
    recollated()
    print("The later Q reading changes only position 265 in unresolved slot 256–270.")
    print("376 cells reproduce and invert exactly under the stipulated 22-column order.")
    print("Masks: 4 overstruck or unclear cells, 2 typewriter blanks, 5 fitted loss cells.")
    print("Strict lexical count: 33 literal, 20 supported, 5 unresolved, total 58.")
    print("With the 5 STOPs: 38 literal, 20 supported, 5 unresolved, total 63.")
    print("Four isolated X marks remain in the positional ledger.")
