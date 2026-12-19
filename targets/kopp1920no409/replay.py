"""Replay the 409 wire, both independent ink states, and the frozen reading."""
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
FROZEN = "evidence/reading-freeze"
PROOF = "evidence/cold-proof"
DIVIDED = False
SOURCES = {"key": "key.json", "transcription": "ciphertext.txt", "reading": f"{FROZEN}/FROZEN_SPANS.tsv"}
SAMPLES = (9, 17, 37, 47, 71, 80, 145, 151, 186, 266)


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


def dicts(name):
    with (HERE / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def ranked_projection(wire, ranks):
    widths = [len(range(column, len(wire), len(ranks))) for column in range(len(ranks))]
    starts = [sum(widths[c] for c, r in enumerate(ranks) if r < rank) for rank in ranks]
    order = [starts[i % len(ranks)] + i // len(ranks) for i in range(len(wire))]
    plain = "".join(wire[i] for i in order)
    inverse = "".join(plain[i] for i in sorted(range(len(wire)), key=lambda i: (ranks[i % len(ranks)], i)))
    assert inverse == wire
    return plain, order


def physical_rows(text_rows):
    return [re.sub(r"\[[^\]]+\]", "", row).split() for row in text_rows]


def manuscript():
    manuscript_groups = dicts("evidence/groups.tsv")
    source_rows = [row["groups"] for row in dicts("evidence/ink-rows.tsv")]
    rows = physical_rows(source_rows)
    groups = []
    locations = []
    service = []
    for group in manuscript_groups:
        page, folio, row, item = (group[name] for name in ("pdf_page", "folio", "row", "ink_item"))
        assert (page, folio) == ("101", "801")
        word = group["literal"]
        if group["kind"] == "service_or_deleted":
            assert not group["start"] and not group["end"]
            service.append((row, item, word))
            continue
        assert group["kind"] == "ciphertext" and int(group["start"]) == len(locations) + 1
        groups.append(word)
        locations.extend(f"{page}:{row}:{item}:{i}" for i in range(1, len(word) + 1))
        assert int(group["end"]) == len(locations)
    assert service == [("5", "3", "CCC50CCC")] and "[CCC50CCC]" in source_rows[4]
    assert groups == [word for row in rows for word in row]
    assert len(groups) == 57 and groups[-1] == "LNXE" and all(len(g) == 5 for g in groups[:-1])
    wire = "".join(groups)
    assert wire == text("ciphertext.txt") and len(wire) == 284 and len(locations) == len(wire)
    return rows, wire, locations


def check_cold(ink_rows, wire, plain, ranks, order):
    for line in text(f"{PROOF}/COLD.sha256").splitlines():
        expected, name = line.split(maxsplit=1)
        assert sha256((HERE / PROOF / name).read_bytes()).hexdigest() == expected
    cold_rows = physical_rows(text(f"{PROOF}/cold.rows").splitlines())
    checked_rows = physical_rows(text(f"{PROOF}/reviewed.rows").splitlines())
    assert [len(r) for r in cold_rows] == [len(r) for r in ink_rows] == [len(r) for r in checked_rows]
    records = []
    position = 1
    for i, triple in enumerate(zip(ink_rows, cold_rows, checked_rows), 1):
        for j, (a, b, c) in enumerate(zip(*triple), 1):
            records.append(tuple(map(str, (i, j, a, b, c, position))))
            position += len(c)
    assert records == [tuple(row.values()) for row in dicts(f"{PROOF}/groups.tsv")]
    assert sum(a == b for _, _, a, b, _, _ in records) == 40
    assert sum(a == c for _, _, a, _, c, _ in records) == 52

    cold = "".join(g for row in cold_rows for g in row)
    checked = "".join(g for row in checked_rows for g in row)
    assert len(cold) == 283 and cold == text(f"{PROOF}/6893-cold.txt")
    assert len(checked) == 284 and checked == text(f"{PROOF}/6893-reviewed.txt")
    cold_projection, _ = ranked_projection(cold, ranks)
    checked_projection, checked_order = ranked_projection(checked, ranks)
    assert checked_order == order
    assert checked_projection == text(f"{PROOF}/reviewed.projection.txt")
    agreement = Counter("masked" if "?" in (a, b) else "match" if a == b else "mismatch"
                        for a, b in zip(wire, checked))
    assert agreement == {"match": 277, "masked": 6, "mismatch": 1}
    assert [(i, a, b) for i, (a, b) in enumerate(zip(wire, checked), 1) if a != b and "?" not in (a, b)] == [
        (171, "M", "N")]
    assert [(str(i), str(j + 1), a, b) for i, (j, a, b) in enumerate(zip(order, plain, checked_projection), 1)] == [
        tuple(row.values()) for row in dicts(f"{PROOF}/projection.tsv")]

    context = json.loads(text("evidence/context-7295.json"))
    assert len(context["wire"]) == 210 and len(context["rank"]) == 27
    other_projection, _ = ranked_projection(context["wire"], context["rank"])
    assert other_projection == context["projection"]
    other_on_here, _ = ranked_projection(checked, context["rank"])
    here_on_other, _ = ranked_projection(context["wire"], ranks)
    saved = text(f"{PROOF}/compare.txt")
    assert f"6893 frozen cold stream projected without insertions {cold_projection}" in saved
    assert f"7295 key on 6893 {other_on_here}" in saved and f"6893 key on 7295 {here_on_other}" in saved
    for length in (5, 6):
        shared = {checked_projection[i:i + length]
                  for i in range(len(checked_projection) - length + 1)
                  if "?" not in checked_projection[i:i + length]
                  and checked_projection[i:i + length] in other_projection}
        assert shared == ({"PEREV"} if length == 5 else set())


def freeze_check(plain):
    for line in text(f"{FROZEN}/FREEZE.sha256").splitlines():
        expected, original_name = line.split(maxsplit=1)
        name = {"../moscow_repeats_2026-12-12/6893.projection.txt": "decryption.txt",
                "freeze.py": f"{FROZEN}/freeze-source.txt"}.get(original_name, f"{FROZEN}/{original_name}")
        data = (HERE / name).read_bytes()
        assert sha256(data).hexdigest() == expected, original_name
    original = text(f"{FROZEN}/FROZEN_READING.md")
    for heading, path in (("Russian", "reading-ru.md"), ("English", "translation.md")):
        body = original.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0].strip()
        assert text(path).split("\n\n", 1)[1] == body
    spans = dicts(f"{FROZEN}/FROZEN_SPANS.tsv")
    assert Counter(s["status"] for s in spans) == {"exact": 26, "needs_repair": 15, "unresolved": 3, "marker": 7}
    cursor = 0
    for span in spans:
        end = int(span["last"])
        assert int(span["first"]) == cursor + 1
        assert plain[cursor:end] == span["literal"]
        cursor = end
    assert cursor == len(plain)
    return {int(s["first"]): s for s in spans}


@lru_cache(maxsize=1)
def verified():
    ink_rows, wire, locations = manuscript()
    key = json.loads(text("key.json"))
    ranks = key["wire_block_for_each_plain_column_zero_based"]
    assert sorted(ranks) == list(range(23)) and key["width"] == 23 and key["model_insertions"] == 0
    assert [i for i, c in enumerate(wire, 1) if c == "?"] == key["ink_mask_positions"] == [6, 184, 246]
    plain, order = ranked_projection(wire, ranks)
    assert plain == text("decryption.txt")
    traced = [(str(i), ch, str(j + 1), locations[j]) for i, (ch, j) in enumerate(zip(plain, order), 1)]
    assert traced == [tuple(row.values()) for row in dicts("evidence/TRACE.tsv")]
    for variant in dicts("evidence/INK_VARIANTS.tsv"):
        pos, projected = (int(variant[name]) for name in ("wire_position", "projection_position"))
        assert order[projected - 1] == pos - 1 and wire[pos - 1] == "?"
    check_cold(ink_rows, wire, plain, ranks, order)
    return freeze_check(plain), order


def mechanical():
    spans, order = verified()
    for start in SAMPLES:
        span = spans[start]
        assert span["status"] == "exact"
        yield str(start), [[(str(order[start + i - 1] + 1), ch) for i, ch in enumerate(span["literal"])]]


def reading():
    spans, _ = verified()
    return {str(start): spans[start]["literal"] for start in SAMPLES}


if __name__ == "__main__":
    verified()
    print("284 literal positions and 57 groups, width 23. Three ink masks and zero inserted slots.")
    print("283-position cold stream retained. Reviewed 284-position stream agrees in 277 visible cells.")
    print("Cross-check with 7295 reproduces both failed transfers and the five-letter overlap.")
    print("Frozen reading reproduces 26 exact lexical spans among 44 non-marker spans.")
