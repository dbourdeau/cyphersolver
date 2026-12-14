"""Replay the provisional width-26 order and its observed/hypothetical positions."""
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "evidence/frozen/cold/COLD_POSITIONS.tsv"}
LEXICAL = {"exact", "restored", "open"}


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def table(name, *, headed=True):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        parse = csv.DictReader if headed else csv.reader
        return list(parse(stream, delimiter="\t"))


def configure():
    key = json.loads(text("key.json"))
    rank = key["wire_block_for_each_plain_column_zero_based"]
    assert rank == [int(v) for v in text("evidence/6701.key").split(",")]
    assert key["width"] == len(rank) == 26 and sorted(rank) == list(range(26))
    assert key["status"] == "provisional"
    assert key["observed_length"] == 689 and key["hypothetical_length"] == 734
    assert key["unobserved_cells"] == 45 and key["wire_gap_after_observed_position"] == 420
    assert key["best_single_cell_offset_at_fixed_order"] == 419
    return rank, key["unobserved_cells"], key["wire_gap_after_observed_position"]


def column_map(length, rank):
    return sorted(range(length), key=lambda i: (rank[i % len(rank)], i))


def project(raw, rank, offset=None, gap=45):
    wire = raw if offset is None else raw[:offset] + "?" * gap + raw[offset:]
    projected = [""] * len(wire)
    for position, glyph in zip(column_map(len(wire), rank), wire):
        projected[position] = glyph
    return "".join(projected)


def verify_manifest(name):
    path = HERE / name
    for line in path.read_text(encoding="ascii").splitlines():
        digest, filename = line.split(maxsplit=1)
        assert sha256((path.parent / filename).read_bytes()).hexdigest() == digest, filename


@lru_cache(maxsize=1)
def verified():
    verify_manifest("evidence/frozen/ink/6701.sha256")
    verify_manifest("evidence/frozen/cold/COLD_FREEZE.sha256")
    rank, gap, seam = configure()
    raw = text("ciphertext.txt")
    assert raw == text("evidence/frozen/ink/6701.txt") and re.fullmatch(r"[A-Z]{689}", raw)
    assert raw.startswith("OTLNEOILDIUBUMIEVUGE") and raw.endswith("ARIN")
    assert raw[415:425] == "HIMTIASECP"
    projection = project(raw, rank, seam, gap)
    assert projection == text("decryption.txt") == text("evidence/frozen/cold/COLD_INPUT.txt")
    assert len(projection) == 734 and projection.count("?") == gap
    assert "".join(projection[i] for i in column_map(len(projection), rank)) == raw[:seam] + "?" * gap + raw[seam:]

    groups = table("evidence/frozen/ink/6701.groups.tsv")
    ink = []
    for index, group in enumerate(groups, 1):
        literal = group["literal"]
        assert int(group["group_index"]) == index
        assert int(group["first_position"]) == len(ink) + 1
        ink.extend((group["pdf_page"], group["body_row"], group["group_in_row"], str(i))
                   for i in range(1, len(literal) + 1))
        assert int(group["last_position"]) == len(ink)
    assert len(groups) == 138 and len(ink) == 689
    assert Counter(group["pdf_page"] for group in groups) == {"130": 84, "131": 54}
    assert Counter(len(group["literal"]) for group in groups) == {5: 137, 4: 1}
    assert "".join(group["literal"] for group in groups) == raw

    by_plain = {}
    for position, plain in enumerate(column_map(len(projection), rank), 1):
        if seam < position <= seam + gap:
            entry = ("?", str(position), "inserted", "", "", "", "")
        else:
            visible = position - gap if position > seam else position
            entry = (raw[visible - 1], str(position), str(visible), *ink[visible - 1])
        by_plain[plain + 1] = entry
    trace = table("evidence/POSITION_TRACE.tsv")
    traced = [(str(p), *by_plain[p]) for p in range(1, 735)]
    assert traced == [tuple(row.values()) for row in trace]

    spans = table("evidence/frozen/cold/COLD_POSITIONS.tsv")
    originals = table("evidence/frozen/cold/COLD_SPANS.tsv")
    exact = table("evidence/frozen/cold/COLD_EXACT.tsv")
    assert len(originals) == len(spans)
    end = 0
    for index, (row, source) in enumerate(zip(spans, originals), 1):
        assert row["span"] == str(index) and int(row["first"]) == end + 1
        end = int(row["last"])
        assert row["projection"] == projection[int(row["first"]) - 1:end]
        assert all(row[key] == value for key, value in source.items())
        if row["status"] == "exact":
            assert "?" not in row["projection"]
    assert end == 734
    assert exact == [row for row in spans if row["status"] == "exact"]
    assert Counter(row["status"] for row in spans) == {
        "exact": 67, "restored": 48, "open": 2, "separator": 26, "control": 2, "restored_control": 2
    }
    for section, filename in (("Russian", "reading-ru.md"), ("English", "translation.md")):
        frozen = text("evidence/frozen/cold/COLD_READING.md").split(f"## {section}\n", 1)[1].split("\n## ", 1)[0].strip()
        assert text(filename).split("\n\n", 2)[-1] == frozen, filename
    return spans, by_plain


def mechanical():
    spans, trace = verified()
    for row in spans:
        if row["status"] not in LEXICAL:
            continue
        positions = range(int(row["first"]), int(row["last"]) + 1)
        cells = [(f"model-{p}" if trace[p][2] == "inserted" else trace[p][2],
                  None if trace[p][0] == "?" else trace[p][0]) for p in positions]
        yield row["first"], [cells]


def reading():
    spans, _ = verified()
    return {row["first"]: (row["projection"] if row["status"] == "exact" else "#" * len(row["projection"]))
            for row in spans if row["status"] in LEXICAL}


if __name__ == "__main__":
    verified()
    print("689 visible letters across 138 groups, 45 hypothetical cells, 734 position-trace rows.")
    print("117 candidate lexical spans: 67 exact, 48 restored, two open. 30 protocol or separator spans.")
