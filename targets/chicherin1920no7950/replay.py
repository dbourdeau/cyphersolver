"""Verify the 6705 cipher rows, provisional projection, and frozen reading without dependencies."""
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt",
           "reading": "evidence/frozen-reading/FIRST_SPANS.tsv"}
FROZEN = "evidence/frozen-reading"
SAMPLES = (34, 37, 48, 63, 165, 205, 239, 306, 425, 505)


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def dicts(name):
    with (HERE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def rows(name):
    with (HERE / name).open(encoding="ascii", newline="") as handle:
        return list(csv.reader(handle, delimiter="\t"))


def verify_freeze():
    for line in text(f"{FROZEN}/FIRST_FREEZE.sha256").splitlines():
        expected, name = line.split(maxsplit=1)
        assert sha256((HERE / FROZEN / name).read_bytes()).hexdigest() == expected, name
    frozen = text(f"{FROZEN}/FIRST_READING.md")
    for heading, path in (("Russian", "reading-ru.md"), ("English", "translation.md")):
        excerpt = frozen.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0].strip()
        assert text(path).split("\n\n", 1)[1] == excerpt, path


def read_wire():
    groups = dicts("evidence/groups.tsv")
    raw = text("ciphertext.txt")
    first = text("evidence/ciphertext-first.txt")
    assert len(groups) == 105 and len(raw) == len(first) == 523
    assert sha256(raw.encode("ascii")).hexdigest() == json.loads(text("key.json"))["literal_wire_sha256"]
    assert [(i, a, b) for i, (a, b) in enumerate(zip(first, raw), 1) if a != b] == [
        (19, "C", "E"), (401, "R", "V")]
    assert Counter(group["pdf_page"] for group in groups) == {"136": 71, "137": 34}
    for page in ("136", "137"):
        local = [g for g in groups if g["pdf_page"] == page]
        assert [group["literal"] for group in local] == text(f"evidence/{page}.rows").split()
    assert first == "".join(text("evidence/136-first.rows").split() + text("evidence/137-first.rows").split())
    assert raw == "".join(group["literal"] for group in groups)
    assert [i for i, letter in enumerate(raw, 1) if letter == "?"] == [377, 378]

    cells = []
    for j, group in enumerate(groups, 1):
        assert int(group["group_index"]) == j and int(group["first_position"]) == len(cells) + 1
        for k, ch in enumerate(group["literal"], 1):
            cells.append((str(len(cells) + 1), group["pdf_page"], group["cipher_row"], f"{j}.{k}",
                          ch, "ink-mask" if ch == "?" else "ink"))
        assert int(group["last_position"]) == len(cells)
    return groups, raw, cells


def layout_check(groups, raw, cells, key):
    rank = key["wire_block_for_each_plain_column_zero_based"]
    width = key["width"]
    assert len(rank) == width == 26 and sorted(rank) == list(range(width))
    inserted = {item["position"] for item in key["model_masks"]}
    assert inserted == {56, 321, 526}
    assert (groups[11]["literal"], groups[64]["literal"]) == ("OQSE", "TVIN")
    for i in range(5):
        for label, selected in (("OQSE", {12}), ("TVIN", {65}), ("pair", {12, 65})):
            parts = []
            for j, row in enumerate(groups, 1):
                group = row["literal"]
                parts.append(group[:i] + "?" + group[i:] if j in selected else group)
            assert "".join(parts) == text(f"recovery/streams/6705rev{label}{i}.txt")
    assert raw == "".join(c[-2] for c in cells)
    observed = iter(cells)
    padded_trace = [("", "", "", "", "?", "layout-mask") if i in inserted else next(observed)
                    for i in range(1, len(raw) + len(inserted) + 1)]
    assert next(observed, None) is None
    wire = "".join(cell[-2] for cell in padded_trace)
    assert wire == text("recovery/streams/6705revpair0.txt") + "?"
    columns = ["" for _ in rank]
    cursor = 0
    for block in range(width):
        column = rank.index(block)
        end = cursor + len(range(column, len(wire), width))
        columns[column] = wire[cursor:end]
        cursor = end
    assert cursor == len(wire)
    projected = "".join(columns[c % width][c // width] for c in range(len(wire)))
    order = sorted(range(len(wire)), key=lambda p: (rank[p % width], p))
    assert "".join(projected[i] for i in order) == wire
    plain_to_wire = {index: wire_pos for wire_pos, index in enumerate(order, 1)}
    assert projected == text("decryption.txt") == text(f"{FROZEN}/projection.txt")

    position_trace = []
    for i, ch in enumerate(projected, 1):
        wire_pos = plain_to_wire[i - 1]
        assert padded_trace[wire_pos - 1][-2] == ch
        position_trace.append((str(i), str(wire_pos), *padded_trace[wire_pos - 1]))
    assert position_trace == [tuple(row.values()) for row in dicts("evidence/position_trace.tsv")]
    winner, = [row for row in rows("recovery/6705v.tsv") if row[1] == "0"]
    assert winner[:3] == ["6705revpair0", "0", "26"]
    assert winner[4] == ",".join(map(str, rank)) == text("recovery/trial-0.key")
    assert winner[5:] == [projected, "525"]
    return projected, plain_to_wire


def span_check(projection):
    near = rows("recovery/tail-near.tsv")
    assert [int(row[0]) for row in near] == [525, 523, 524, 522, 521]
    tail = [row[2] for row in near]
    pair = [row[5] for row in rows("recovery/rev.tsv") if row[0].startswith("6705revpair") and row[1] == "0"]
    assert len(pair) == len(tail) == 5 and all(len(p) == 526 for p in tail + pair)
    assert sum(len(set(values)) == 1 for values in zip(*tail)) == 521
    spans = dicts(f"{FROZEN}/FIRST_SPANS.tsv")
    assert Counter(row["status"] for row in spans) == {"exact": 61, "repaired": 14, "marker": 22, "uncertain": 3}
    stability = []
    cursor = 0
    for span in spans:
        start, end = int(span["start"]), int(span["end"])
        assert start == cursor + 1 and projection[cursor:end] == span["literal"]
        stable_tail = all(p[cursor:end] == span["literal"] for p in tail)
        stable_pair = all(p[cursor:end] == span["literal"] for p in pair)
        stability.append((str(int(stable_tail)), str(int(stable_pair))))
        cursor = end
    assert cursor == len(projection)
    rendered = dicts("evidence/word_stability.tsv")
    assert [(tuple(r.values())[:-2], tuple(r.values())[-2:]) for r in rendered] == [
        (tuple(span.values()), flags) for span, flags in zip(spans, stability)]
    assert sum(span["status"] == "exact" and flags == ("1", "1") for span, flags in zip(spans, stability)) == 52
    return {int(span["start"]): span for span in spans}


@lru_cache(maxsize=1)
def verified():
    verify_freeze()
    projection, mapping = layout_check(*read_wire(), json.loads(text("key.json")))
    return span_check(projection), mapping


def mechanical():
    spans, mapping = verified()
    for start in SAMPLES:
        span = spans[start]
        assert span["status"] == "exact"
        yield str(start), [[(str(mapping[start - 1 + offset]), ch) for offset, ch in enumerate(span["literal"])]]


def reading():
    spans, _ = verified()
    return {str(start): spans[start]["literal"] for start in SAMPLES}


if __name__ == "__main__":
    verified()
    print("105 groups and 523 manuscript positions. Two ink masks, three added model masks.")
    print("The 526-position projection and its inverse agree at width 26.")
    print("61 exact lexical forms in the frozen reading, 52 stable across both sets of close layouts.")
