#!/usr/bin/env python3
"""Replay the editorial relocation of group 74 while auditing all received letters."""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay as original
HEIGHT, WIDTH = 40, 21
WINDOW = range(366, 496)
GROUPS = {74: "GTICY", 75: "LZRRI", 76: "PEAEU"}
FIELDS = ("row", "column", "wire_cell", "glyph", "state", "group", "ink_position")
PLACEMENT_NOTES = {
    "31:12": "The placed G supports Guchkov. The expected V remains unobserved.",
    "32:7": "The placed T matches the proposed word. Two other cells are still unknown.",
    "33:5": "The placed I fills the previous gap. The initial U still conflicts with N.",
    "34:9": "The placed C fills one slot. The expected V remains unobserved.",
    "34:21": "The placed Y fills one slot. One unknown and two contradictions remain.",
}


def coord(cell):
    row, col = divmod(cell, WIDTH)
    return f"{row + 1}:{col + 1}"


def offset(text):
    row, col = map(int, text.split(":"))
    return (row - 1) * WIDTH + col - 1


def read_ink():
    return {
        int(row["first_letter"]) + index: (int(row["group"]), letter)
        for row in original.tsv("transcription.tsv")
        for index, letter in enumerate(row["ink"])
    }


def read_fit():
    flat, excluded = original.replay()
    wire = {}
    for cell in original.tsv("cells.tsv"):
        model_cell = int(cell["received_block"]) * HEIGHT + int(cell["row"])
        group = cell["source"].split()
        group = int(group[1]) if group[0] == "group" else None
        ink = int(cell["ink_position"]) if cell["ink_position"] else None
        wire[model_cell] = (cell["letter"], group, ink)
    order_array = json.loads(original.read("key.json"))["received_block_order_zero_based"]
    return flat, excluded, wire, order_array


def place(wire, ink, starts):
    revised = wire.copy()
    for cell in WINDOW:
        revised[cell] = ("?", None, None)
    current_end = WINDOW.start
    for group, start in zip(GROUPS, starts):
        if start is None:
            continue
        source = [(i, ch) for i, (number, ch) in ink.items() if number == group]
        assert "".join(ch for _, ch in source) == GROUPS[group]
        slots = range(start, start + len(source))
        assert start >= current_end and slots[-1] in WINDOW
        for slot, (i, char) in zip(slots, source):
            revised[slot] = (char, group, i)
        current_end = slots.stop
    return revised


def grid_cells(wire, order):
    return [
        (row, col, block * HEIGHT + row, *wire[block * HEIGHT + row])
        for row in range(1, HEIGHT + 1)
        for col, block in enumerate(order, 1)
    ]


def ledger_state(cell, group, ink):
    if ink is not None:
        return "supported_relocation" if group == 74 else "retained"
    return "unassigned_boundary" if cell in WINDOW else "short_group_placeholder"


def revise_alignment(flat):
    assembled = []
    for row in original.tsv("evidence/reading/ALIGNMENT.tsv"):
        start, end = offset(row["start"]), offset(row["end"]) + 1
        visible = flat[start:end]
        if visible != row["visible_fit"]:
            row["note"] = PLACEMENT_NOTES.get(
                row["start"], "One old boundary assignment is withheld. See the frozen alignment for the original proposal."
            )
        row["visible_fit"] = visible
        row["missing"] = str(visible.count("?"))
        proposed = row["proposal"]
        if proposed:
            row["different"] = str(sum(a != "?" and a != b for a, b in zip(visible, proposed)))
        level = row["level"]
        if row["start"] == "31:12":
            assert visible == "GUCHKO?A" and proposed == "GUCHKOVA"
            row["level"] = "supported"
        if level == "strict":
            assert proposed == visible
        if row["level"] == "supported":
            assert int(row["different"]) <= 1
            assert len(visible) - int(row["missing"]) >= max(2, (len(visible) + 1) // 2)
        assembled.append(row)
    fields = tuple(assembled[0])
    return original.as_tsv(fields, [tuple(row[f] for f in fields) for row in assembled])


def derive():
    original_flat, excluded, frozen, order = read_fit()
    ink = read_ink()
    assert sorted(ink) == list(range(1, 725))
    projections = {}
    variants = []
    for record in original.tsv("placement-variants.tsv"):
        name = record["variant"]
        starts = tuple(int(record[f"group_{n}"]) if record[f"group_{n}"] else None for n in GROUPS)
        blocks = order.copy()
        if record["swap_absent_columns"] == "yes":
            blocks[17], blocks[20] = blocks[20], blocks[17]
        projection = grid_cells(place(frozen, ink, starts), blocks)
        projections[name] = projection
        grid = "".join(cell[3] for cell in projection)
        variants.extend((name, start // WIDTH + 1, grid[start:start + WIDTH])
                        for start in range(0, len(grid), WIDTH))
    baseline = projections["baseline"]
    revised = projections["editorial"]
    assert "".join(cell[3] for cell in baseline) == original_flat
    assert [(row, col, absolute, letter) for row, col, absolute, letter, group, _ in revised
            if group == 74] == [(31 + i, 12, 391 + i, letter) for i, letter in enumerate("GTICY")]
    changed = [(i, a, b) for i, (a, b) in enumerate(zip(baseline, revised)) if a != b]
    assert len(changed) == 20
    assert all(a[2] in WINDOW for _, a, _ in changed)

    counts = Counter(ledger_state(cell, group, ink_pos) for _, _, cell, _, group, ink_pos in revised)
    assert counts == {"retained": 707, "supported_relocation": 5,
                      "unassigned_boundary": 125, "short_group_placeholder": 3}

    old_by_ink = {x[-1]: x for x in baseline if x[-1] is not None}
    new_by_ink = {x[-1]: x for x in revised if x[-1] is not None}
    exclusions = {x[3] for x in excluded}
    assert len(old_by_ink) == 722 and len(new_by_ink) == 712 and len(exclusions) == 2
    assert all((group, char) == (new_by_ink[i][4], new_by_ink[i][3])
               for i, (group, char) in ink.items() if i in new_by_ink)
    rows = []
    for i, (group, letter) in ink.items():
        a, b = old_by_ink.get(i), new_by_ink.get(i)
        if b:
            state = "supported_relocation" if group == 74 else "retained"
        elif group in {75, 76}:
            assert a
            state = "unlocated_received"
        else:
            assert i in exclusions and a is None
            state = "original_fit_exclusion"
        rows.append((i, group, letter, a[2] if a else "", b[2] if b else "",
                     f"{a[0]}:{a[1]}" if a else "", f"{b[0]}:{b[1]}" if b else "", state))
    assert Counter(row[-1] for row in rows) == {
        "retained": 707, "supported_relocation": 5, "unlocated_received": 10,
        "original_fit_exclusion": 2,
    }

    flat = "".join(cell[3] for cell in revised)
    outputs = {
        "revision-grid.txt": "".join(flat[i:i + WIDTH] + "\n" for i in range(0, len(flat), WIDTH)),
        "revision-cells.tsv": original.as_tsv(
            FIELDS, [(r, c, cell, letter, ledger_state(cell, g, i), g, i)
                     for r, c, cell, letter, g, i in revised]),
        "ink-ledger.tsv": original.as_tsv(
            ("ink_position", "group", "letter", "old_wire_cell", "revised_wire_cell",
             "old_grid_cell", "revised_grid_cell", "state"), rows),
        "revision-deltas.tsv": original.as_tsv(
            ("grid_cell", "wire_cell", "old_glyph", "revised_glyph", "old_group", "revised_group"),
            [(coord(i), a[2], a[3], b[3], a[4], b[4]) for i, a, b in changed]),
        "variant-grids.tsv": original.as_tsv(("variant", "row", "literal_fit"), variants),
        "revision-alignment.tsv": revise_alignment(flat),
    }
    return outputs, original_flat, flat, counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate derived review tables")
    args = parser.parse_args()
    outputs, original_flat, flat, counts = derive()
    alignment = "revision-alignment.tsv"
    for name, body in outputs.items():
        if args.write:
            (HERE / name).write_text(body, encoding="utf-8")
        else:
            assert original.read(name) == body, name
    old_mean, old_counts, _ = original.make_edition(original_flat)
    mean, totals, edition = original.make_edition(flat, alignment)
    if args.write:
        (HERE / "revision-reading.tsv").write_text(edition, encoding="utf-8")
    else:
        assert original.read("revision-reading.tsv") == edition
        profile = json.loads(original.read("profile.json"))["outcome"]
        words = sum(totals.values())
        assert profile["fraction_read"] == round(totals["strict"] / words, 6)
        assert profile["texts"][0]["cipher_words"] == words
        assert profile["texts"][0]["holes"] == words - totals["strict"]
    assert mean == old_mean
    check = runpy.run_path(str(HERE / "evidence/reading/check_columns.py"))
    anchors = check["load_expected"](HEIGHT, WIDTH)
    grammar_counts = []
    for block in (original_flat, flat):
        rows = [block[i:i + WIDTH] for i in range(0, len(block), WIDTH)]
        count, _ = check["comparison"](list(zip(*rows)), anchors)
        grammar_counts.append(count)
    assert grammar_counts == [
        {"match": 501, "hole": 74, "mismatch": 23},
        {"match": 506, "hole": 78, "mismatch": 14},
    ]
    assert old_counts == {"strict": 27, "supported": 48, "unread": 70, "mark": 0}
    print("GTICY moves from wire cells 481–485 to 391–395, grid column 12 rows 31–35.")
    print(f"Cells {len(flat)}. Placed {len(flat) - flat.count('?')}. Unassigned {flat.count('?')}.")
    print(f"Boundary cells with no assignment {counts['unassigned_boundary']}."
          " Ten letters from groups 75–76 remain in the ink ledger. Two earlier exclusions are retained.")
    for label, count, grammar in zip(("original", "revised"), (old_counts, totals), grammar_counts):
        print(f"{label} fit-derived anchors: {grammar['match']} matches, {grammar['hole']} holes, "
              f"{grammar['mismatch']} mismatches.")
        print(f"{label}: {count['strict']}/{sum(count.values())} exact, {count['supported']} aligned holes,"
              f" {count['unread']} estimated unread words.")


if __name__ == "__main__":
    main()
