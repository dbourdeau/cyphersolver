"""Replay the provisional SALAMBO order while retaining the original 837 positions."""
import argparse
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import io
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
INK = "evidence/frozen/ink"
READ = "evidence/frozen/reading"
DIVIDED = False
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": "evidence/anchors.tsv"}
ANCHORS = (
    "XROPPX", "EGOPRIEZD", "POLNOMOCIII", "SNAMI", "VBERLINE", "BYLGLAVNYI",
    "VSIAKOGO", "PRELATA", "VESTI", "CHEREZX", "GOTOVY", "BAZISE",
    "DEKRETOV", "BUDEMOTNOSITQSIAKNEI",
)
REVISIONS = (
    ("Russian", "и [неразборчивое лицо или оборот] ведёт [переговоры] с [вами] в Берлине.",
     "и [пусть ведёт переговоры с вами в Берлине]."),
    ("English", "and [unclear person or connective] is conducting talks with [you] in Berlin.",
     "and [let him conduct talks with you in Berlin]."),
)


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def table(name, *, headed=True):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        parse = csv.DictReader if headed else csv.reader
        return list(parse(stream, delimiter="\t"))


def require_hashes(name):
    manifest = HERE / name
    for line in manifest.read_text(encoding="ascii").splitlines():
        want, file = line.split(maxsplit=1)
        assert sha256((manifest.parent / file).read_bytes()).hexdigest() == want, file


def column_map(length, rank):
    assert sorted(rank) == list(range(len(rank)))
    return [pos for col in sorted(range(len(rank)), key=rank.__getitem__)
            for pos in range(col, length, len(rank))]


def project(wire, rank):
    result = [""] * len(wire)
    for position, character in zip(column_map(len(wire), rank), wire):
        result[position] = character
    return "".join(result)


def serialize(header, rows):
    result = io.StringIO()
    out = csv.writer(result, delimiter="\t", lineterminator="\n")
    out.writerow(header)
    out.writerows(rows)
    return result.getvalue()


def normalize(groups):
    """Map every framed cell to a photographed position or a distinct assumed mask."""
    framed, edits, address = [], [], []
    for row in groups:
        group = row["group"]
        start = int(row["start_1based"])
        page, line, index = (row[key] for key in ("pdf_page", "body_line", "group_on_line"))
        coords = (page, line, index)
        assert len(address) + 1 == start
        regular = []
        for number, char in enumerate(group, 1):
            position = start + number - 1
            slot = (str(position), *coords, str(number))
            address.append(slot)
            if group == "HSAYWS" and number == 5:
                assert char == "W"
                edits.append((*coords, group, "HSAYS", "omit ink W from fitted stream", position))
                continue
            regular.append((char, "ink_mask" if char == "?" else "ink", *slot))
        if len(group) == 4:
            regular.append(("?", "framing_mask", "", *coords, ""))
            edits.append((*coords, group, group + "?", "append inferred mask to group", ""))
        assert len(regular) == 5
        framed.extend(regular)
        assert len(address) == int(row["end_inclusive"])
    return framed, edits, address


@lru_cache(maxsize=1)
def reconstruct():
    require_hashes(f"{INK}/SHA256SUMS")
    require_hashes(f"{INK}/FIRST_PASS.sha256")
    require_hashes(f"{READ}/FIRST_FREEZE.sha256")
    key = json.loads(text("key.json"))
    rank = key["wire_block_for_each_plain_column_zero_based"]
    assert len(rank) == key["width"] == 28 and key["status"] == "provisional"
    assert rank == [int(v) for v in text("evidence/6887.key").split(",")]
    raw = text("ciphertext.txt")
    assert raw == text(f"{INK}/6887.txt") == text("evidence/records/6887final.txt") == text("evidence/records/6887vetted.txt")
    early = text("evidence/records/6887ink.txt")
    assert early == text("evidence/records/6887base.txt") == text(f"{INK}/6887-first.txt")
    assert len(raw) == len(early) == key["observed_length"] == 837
    assert re.fullmatch(r"[A-Z?]{837}", raw) and raw.count("?") == 9 and early.count("?") == 7
    assert raw.startswith("LOKOQIKPECOTASA") and raw.endswith("NSOKT")
    groups = table(f"{INK}/6887-ledger.tsv")
    assert len(groups) == 168
    assert Counter((g["pdf_page"] for g in groups)) == {"7": 87, "8": 81}
    assert Counter(len(g["group"]) for g in groups) == {4: 4, 5: 163, 6: 1}
    assert "".join(g["group"] for g in groups) == raw
    framed, edits, address = normalize(groups)
    regular = "".join(row[0] for row in framed)
    assert len(regular) == key["regularized_length"] == 840 and regular.count("?") == 13
    assert regular == text("evidence/normalized-840.txt")

    pivot, gap = key["gap_after_regularized_position"], key["gap_placeholders"]
    assert pivot == 655 and gap == 6
    assert (framed[pivot - 1][2], framed[pivot][2]) == ("652", "653")
    assert regular[pivot-5:pivot+5] == "HOWNIMITOA"
    encoded = framed[:pivot] + [("?", "gap_mask", "", "", "", "", "")] * gap + framed[pivot:]
    assert len(encoded) == key["hypothetical_length"] == 846
    wire = "".join(row[0] for row in encoded)
    projection = project(wire, rank)
    assert projection == text("decryption.txt") == text(f"{READ}/6887.projection.txt")
    order = column_map(len(wire), rank)
    assert "".join(projection[index] for index in order) == wire
    assert sorted(i + 1 for i in order[pivot:pivot + gap]) == [591, 619, 647, 675, 703, 731]
    assert Counter(row[1] for row in encoded) == {"ink": 827, "ink_mask": 9, "framing_mask": 4, "gap_mask": 6}
    trace = {i + 1: (i + 1, *row, wire_position) for wire_position, (row, i) in enumerate(zip(encoded, order), 1)}
    assert [trace[i][1] for i in range(1, 847)] == list(projection)

    changes = [(i, a, b, *address[i-1][1:]) for i, (a, b) in enumerate(zip(early, raw), 1) if a != b]
    assert [row[0] for row in changes] == [5, 92, 405, 417, 421, 530, 709, 710]
    runs = table(f"{READ}/literal_spans.tsv")
    assert len(runs) == 14
    end = 0
    for number, row in enumerate(runs, 1):
        assert int(row["span"]) == number and int(row["start"]) == end + 1
        end = int(row["end"])
        assert projection[int(row["start"]) - 1:end] == row["projection"]
    assert end == 846
    anchors = []
    cursor = 0
    for anchor in ANCHORS:
        start = projection.index(anchor, cursor)
        cursor = start + len(anchor)
        anchors.append((start + 1, cursor, anchor))
    files = {
        "evidence/normalization.tsv": serialize(("pdf_page", "body_line", "group_on_line", "ink", "framed", "action", "omitted_ink_position"), edits),
        "evidence/ink-revisions.tsv": serialize(("ink_position", "first", "revised", "pdf_page", "body_line", "group_on_line", "character_in_group"), changes),
        "evidence/position-trace.tsv": serialize(("projected_position", "character", "kind", "ink_position", "pdf_page", "body_line", "group_on_line", "character_in_group", "modelled_wire_position"),
                                                 [trace[i] for i in range(1, 847)]),
        "evidence/anchors.tsv": serialize(("start", "end", "literal"), anchors),
        "evidence/editorial-edits.tsv": serialize(("language", "first_freeze", "marked_proposal"), REVISIONS),
    }
    frozen = text(f"{READ}/FIRST_READING.md")
    for (language, old, new), filename in zip(REVISIONS, ("reading-ru.md", "translation.md")):
        section = frozen.split(f"## {language}\n", 1)[1].split("\n## ", 1)[0].strip()
        assert section.count(old) == 1
        title = "Provisional Russian reading" if language == "Russian" else "Provisional English rendering"
        intro = "Brackets indicate conjecture. The numbered passages refer to the frozen projection spans. The marked Berlin instruction uses the later comparison with the neighboring dispatch. The opening and final clause remain open."
        files[filename] = f"# {title}\n\n{intro}\n\n{section.replace(old, new)}\n"
    return trace, anchors, projection, files


def verified():
    trace, anchors, projection, files = reconstruct()
    for name, content in files.items():
        assert (HERE / name).read_text(encoding="utf-8") == content, name
    return trace, anchors, projection


def segments(anchors):
    cursor = 1
    for start, end, _ in anchors:
        if start > cursor:
            yield cursor, start - 1, False
        yield start, end, True
        cursor = end + 1
    yield cursor, 846, False


def mechanical():
    trace, anchors, _ = verified()
    for start, end, _ in segments(anchors):
        cells = []
        for index in range(start, end + 1):
            _, char, _, observed, *_ = trace[index]
            cells.append((observed or f"model-{index}", None if char == "?" else char))
        yield str(start), [cells]


def reading():
    _, anchors, projection = verified()
    return {str(start): (projection[start - 1:end] if exact else "#" * (end - start + 1))
            for start, end, exact in segments(anchors)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-evidence", action="store_true")
    args = parser.parse_args()
    if args.write_evidence:
        for name, content in reconstruct()[3].items():
            (HERE / name).write_bytes(content.encode("utf-8"))
    verified()
    print("837 ink positions across 168 groups, 840 after framing, 846 with the hypothesized gap.")
    print("Eight image-pass revisions, nine ink masks, four framing masks, six gap masks and one recorded omission.")
    print("Fourteen editorial runs, 14 exact anchor strings and two bracketed Berlin-instruction updates.")
