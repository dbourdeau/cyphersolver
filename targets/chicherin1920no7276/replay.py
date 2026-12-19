"""Rebuild the conditional width-21 layouts and trace every projected cell."""
from argparse import ArgumentParser
from array import array
from collections import Counter
import csv
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / "evidence"
RECOVERY = HERE / "recovery"
DIVIDED = False
SOURCES = {
    "key": "key.json",
    "transcription": "ink.txt (266-position fitted subset with four supplied masks)",
    "reading": "evidence/reading-spans.tsv",
}


def tape(path):
    return path.read_text(encoding="ascii").strip()


def ledger(name):
    with (EVIDENCE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def fit_rows(name):
    with (RECOVERY / f"{name}.tsv").open(encoding="ascii", newline="") as handle:
        return list(csv.reader(handle, delimiter="\t"))


def transposition(wire, rank, source=None):
    """Map equally ranked cells into rows from their ciphertext blocks."""
    order = sorted(range(len(wire)), key=lambda position: rank[position % len(rank)])
    text, trace = [""] * len(wire), [None] * len(wire)
    for index, plain in enumerate(order):
        text[plain] = wire[index]
        trace[plain] = (index + 1, source[index] if source else index + 1)
    assert "".join(text[index] for index in order) == wire
    return "".join(text), trace


def layout(chunks, setup, *, keep_repeat=False):
    """Apply four mask sites and one deletion to the typed groups."""
    groups = []
    start = 1
    for chunk in chunks:
        groups.append((chunk, list(range(start, start + len(chunk)))))
        start += len(chunk)
    if "KR" in chunks:
        index = chunks.index("KR")
        (left, left_ids), (right, right_ids) = groups[index:index + 2]
        assert (left, right) == ("KR", "IO")
        groups[index:index + 2] = [("KRIO", left_ids + right_ids)]
    repeats = [i for i, (chunk, _) in enumerate(groups) if chunk == "PIGVA"]
    assert len(repeats) == 2 and repeats[1] == repeats[0] + 1
    if not keep_repeat:
        del groups[repeats[1]]
    assert [word for word, _ in groups if len(word) == 4] in (
        ["?WAJ", "XUKI", "KRIO", "TKNM"], ["RWAJ", "XUKI", "KRIO", "TKNM"])
    parts, trace = [], []
    insertions = iter(setup[:4])
    for group, positions in groups:
        if len(group) == 4:
            offset = next(insertions)
            group = group[:offset] + "?" + group[offset:]
            positions.insert(offset, None)
        elif len(group) == 6:
            assert group == "SKESEB"
            offset = setup[-1]
            group = group[:offset] + group[offset + 1:]
            del positions[offset]
        parts.append(group)
        trace.extend(positions)
    result = "".join(parts)
    original = "".join(chunks)
    assert result == "".join(original[i - 1] if i else "?" for i in trace)
    return result, trace


def key_setup(config):
    return (*config["mask_insertion_offsets_zero_based"], config["SKESEB_deletion_offset_zero_based"])


@lru_cache(maxsize=1)
def inputs():
    key = json.loads((HERE / "key.json").read_text())
    rank = key["wire_block_for_each_plain_column_zero_based"]
    assert key["width"] == len(rank) == 21 and sorted(rank) == list(range(21))
    chunks = (EVIDENCE / "ink-rows.txt").read_text().split()
    raw = tape(HERE / "ink.txt")
    assert "".join(chunks) == raw and (len(raw), raw.count("?")) == (268, 8)
    assert "".join(r["literal"] for r in ledger("ink-groups.tsv")) == raw
    assert tape(HERE / "ink-no-final-o.txt") == raw[:-1] and raw[-1] == "O"
    cold_chunks = (EVIDENCE / "cold-rows.txt").read_text().split()
    cold = tape(HERE / "cold-grid.txt")
    assert "".join(cold_chunks) == cold and (len(cold), cold.count("?")) == (269, 7)
    assert "".join(r["literal"] for r in ledger("cold-groups.tsv")) == cold
    assert cold[133:138] == "KR?IO"
    cold_chunks[cold_chunks.index("KR?IO")] = "KRIO"
    cold_visible = "".join(cold_chunks)
    assert cold_visible == tape(HERE / "cold-visible.txt")
    assert cold_visible[:-1] == tape(HERE / "cold-visible-no-final-o.txt")
    assert len(cold_visible) == 268 and cold_visible.count("?") == 6
    assert Counter("tie" if a == b else "difference" for a, b in zip(raw, cold_visible)
                   if a != "?" and b != "?") == {"tie": 247, "difference": 9}
    first_setup = key_setup(key["first_width_21_layout"])
    best_setup = key_setup(key["preferred_layout"])
    first, first_map = layout(chunks, first_setup)
    best, best_map = layout(chunks, best_setup)
    assert first == tape(HERE / "first-fit-input.txt") and best == tape(HERE / "fitted-input.txt")
    assert (len(first), first.count("?"), len(best), best.count("?")) == (266, 12, 266, 12)
    assert set(range(1, 269)) - set(best_map) == {237, 238, 239, 240, 241, 251}
    assert best_map.count(None) == 4
    streams = {
        "6889raw": raw, "6889end": raw[:-1], "6889fold": raw.replace("PIGVAPIGVA", "PIGVA"),
        "6889restore0": layout(chunks, (0, 0, 0, 0, 5))[0],
        "6889restore2": layout(chunks, (2, 2, 2, 2, 5))[0],
        "6889restore4": first, "6889best": best,
    }
    return chunks, cold_chunks, rank, best_setup, best_map, first_map, streams


@lru_cache(maxsize=1)
def compared():
    chunks, cold_chunks, rank, setup, best_map, first_map, streams = inputs()
    best, positions = transposition(streams["6889best"], rank, best_map)
    first, _ = transposition(streams["6889restore4"], rank, first_map)
    assert best == tape(HERE / "decryption.txt")
    assert sum(a != b for a, b in zip(best, first)) == 10
    assert positions[251][1] == 268 and best[249:253] == "STOP"
    assert best[262] == "?" and positions[262][1] is None
    assert best[264] == "B" and positions[264][1] is not None
    for i, r in enumerate(ledger("provenance.tsv"), 1):
        literal = int(r["literal_cipher"]) if r["literal_cipher"] else None
        assert (int(r["plain"]), int(r["conditional_cipher"]), literal, r["best"], r["restore4"]) == (
            i, positions[i - 1][0], positions[i - 1][1], best[i - 1], first[i - 1]
        )
    for name, expected in (("6889restore4", first), ("6889best", best)):
        chosen, = (r for r in fit_rows("library") if r[:3] == [name, "0", "21"])
        assert list(map(int, chosen[4].split(","))) == rank and chosen[-1] == expected
    first_record, = (r for r in fit_rows("partial") if r[:3] == ["6889restore4", "0", "21"])
    assert first_record[-1] == first
    raw = streams["6889raw"]
    fixed_layouts = {
        "literal268": raw, "body267_no_final_O": raw[:-1], "folded263": streams["6889fold"],
        "restore0": streams["6889restore0"], "restore2": streams["6889restore2"],
        "restore4": streams["6889restore4"], "restore4_no_final_O": streams["6889restore4"][:-1],
        "best": streams["6889best"], "best_mask_final_O": streams["6889best"][:-1] + "?",
        "best_no_final_O": streams["6889best"][:-1],
        "best_keep_both_PIGVA": layout(chunks, setup, keep_repeat=True)[0],
        "best_keep_both_PIGVA_no_final_O": layout(chunks, setup, keep_repeat=True)[0][:-1],
    }
    saved = ledger("fixed-controls.tsv")
    assert set(fixed_layouts) == {r["variant"] for r in saved}
    for r in saved:
        wire = fixed_layouts[r["variant"]]
        assert (int(r["cells"]), int(r["masks"]), r["projection"]) == (
            len(wire), wire.count("?"), transposition(wire, rank)[0])
    cold_visible = "".join(cold_chunks)
    fixed_layouts.update({
        "cold_grid269": tape(HERE / "cold-grid.txt"),
        "cold_visible268": cold_visible,
        "cold_visible267": cold_visible[:-1],
        "cold_transfer266": layout(cold_chunks, setup)[0],
        "cold_measured_gap266": layout(cold_chunks, (3, 3, 2, 2, 4))[0],
    })
    cold = ledger("cold-transfer.tsv")
    assert len(cold) == 5
    assert {r["variant"] for r in cold} == {n for n in fixed_layouts if n.startswith("cold_")}
    for r in cold:
        wire = fixed_layouts[r["variant"]]
        assert (int(r["cells"]), int(r["masks"]), r["projection"]) == (
            len(wire), wire.count("?"), transposition(wire, rank)[0])
    return best, positions, fixed_layouts


def editorial():
    best, trace, _ = compared()
    last = 0
    for r in ledger("reading-spans.tsv"):
        assert int(r["start"]) == last + 1
        start, last = last, int(r["stop"])
        assert r["projection"] == best[start:last]
        yield str(start + 1), r, trace[start:last]
    assert last == len(best)


def mechanical():
    for label, row, trace in editorial():
        units = [(str(literal) if literal is not None else f"supplied-{cipher}",
                  None if char == "?" else char)
                 for (cipher, literal), char in zip(trace, row["projection"])]
        yield label, [units]


def reading():
    result = {}
    for label, row, _ in editorial():
        if row["class"] == "exact":
            assert row["projection"] == row["proposed"] and "?" not in row["projection"]
            value = row["projection"]
        elif row["class"] == "restored":
            assert row["proposed"] != row["projection"]
            value = f"[{row['proposed']}]"
        else:
            assert row["class"] in {"unresolved", "separator"}
            value = "#" * len(row["projection"])
        result[label] = value
    return result


def read_model(path):
    table = array("f", path.read_bytes())
    if sys.byteorder != "little":
        table.byteswap()
    assert len(table) == 27 ** 4
    return table


def score(plain, table):
    prefix, total = 27 ** 3 - 1, 0.0
    for letter in plain:
        index = prefix * 27 + (26 if letter == "?" else ord(letter) - ord("A"))
        total += table[index]
        prefix = index % 27 ** 3
    return total / len(plain)


def verify_search(model):
    chunks, _, rank, _, _, _, _ = inputs()
    best, _, fixed_layouts = compared()
    table = read_model(model)
    alternatives = []
    for setup in product(range(5), range(5), range(5), range(5), range(6)):
        wire, _ = layout(chunks, setup)
        plain, _ = transposition(wire, rank)
        alternatives.append((score(plain, table), setup, plain, wire))
    alternatives.sort(reverse=True)
    expected = "".join(f"{v:.7f}\t{setup}\t{plain}\t{wire}\n"
                       for v, setup, plain, wire in alternatives)
    assert len(alternatives) == 3750 and alternatives[0][2] == best
    assert expected.encode("ascii") == (RECOVERY / "library-layouts.tsv").read_bytes()
    print(f"All {len(alternatives)} ranked alternatives agree; best {alternatives[0][0]:.9f}, second {alternatives[1][0]:.9f}.")
    saved = {r["variant"]: r for r in ledger("fixed-controls.tsv")}
    cross = {r["variant"]: r for r in ledger("cold-transfer.tsv")}
    assert set(saved).isdisjoint(cross) and set(saved) | set(cross) == set(fixed_layouts)
    for name, wire in fixed_layouts.items():
        plain, _ = transposition(wire, rank)
        value = score(plain, table)
        if name in saved:
            assert saved[name]["fixed_key_score"] == f"{value:.9f}"
        else:
            assert cross[name]["fixed_order_score"] == f"{value:.9f}"
        print(name, len(wire), wire.count("?"), f"{value:.9f}", plain, sep="\t")


def main():
    parser = ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--streams", type=Path)
    options.add_argument("--projections", action="store_true")
    options.add_argument("--positions", action="store_true")
    options.add_argument("--model", type=Path)
    args = parser.parse_args()
    best, trace, layouts = compared()
    if args.streams:
        args.streams.mkdir()
        for name, wire in inputs()[-1].items():
            (args.streams / f"{name}.txt").write_bytes((wire + "\n").encode("ascii"))
    elif args.projections:
        rank = inputs()[2]
        for name, wire in layouts.items():
            print(name, transposition(wire, rank)[0], sep="\t")
    elif args.positions:
        print("plain\tfitted\tprinted\tletter")
        for i, ((cipher, literal), letter) in enumerate(zip(trace, best), 1):
            print(i, cipher, literal or "", letter, sep="\t")
    elif args.model:
        verify_search(args.model)
    else:
        print("268 printed positions / 267 without the terminal O; cold grid 269 including one blank.")
        print("Conditional 266: 268 minus 6 printed cells plus 4 masks; 12 masks total.")
        print("Two fitted 266-position projections agree at 256/266.")
        counts = Counter(row["class"] for _, row, _ in editorial())
        print("Editorial span classes:", dict(counts))


if __name__ == "__main__":
    main()
