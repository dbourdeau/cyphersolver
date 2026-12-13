"""Replay the two independent fitted orders and distinguish ink, framing and collation."""
import argparse
import csv
from functools import lru_cache
from hashlib import sha256
import io
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
INK = "evidence/frozen/ink"
COLL = "evidence/collation"
FIT = "evidence/fit"
READ = "evidence/frozen/reading"
DIVIDED = False
SOURCES = {"key": "wires/INDEX.md", "transcription": "wires/INDEX.md",
           "reading": "evidence/anchors.tsv"}
SPECS = {
    "467": ("6695", "6695.revised", "6695g0to999", 999, 25, (0, 3, 5, 4, 1, 0, 5)),
    "468": ("6696", "6696", "6696g4", 729, 27, (0, 4, 3, 0, 5, 2, 2)),
}
ANCHORS = {
    "467": ("LAPINSKOGO", "PARTII", "PRIHODITSIA", "PILSUDSKIM", "PILSUDSKOGO", "OTKRYTO", "MINISTR",
            "MASSE", "DEMUBILIZACII"),
    "468": ("LAPISNKOGO", "PODCHERKIVAO", "PILSUDIKOGO", "PEREGOVORAH", "PARTIISTOP"),
}


def text(relative):
    return (HERE / relative).read_text(encoding="utf-8").strip()


def records(relative):
    with (HERE / relative).open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream, delimiter="\t"))


def encode_tsv(rows):
    data = io.StringIO()
    csv.writer(data, delimiter="\t", lineterminator="\n").writerows(rows)
    return data.getvalue()


def slots(length, order):
    assert sorted(order) == list(range(len(order)))
    return [p for col in sorted(range(len(order)), key=order.__getitem__)
            for p in range(col, length, len(order))]


def project(wire, order):
    projected = [""] * len(wire)
    for position, letter in zip(slots(len(wire), order), wire):
        projected[position] = letter
    result = "".join(projected)
    assert "".join(result[pos] for pos in slots(len(wire), order)) == wire
    return result


def reviewed_groups(wire):
    rows = text(f"{INK}/{wire}.reviewed.rows").splitlines()
    assert len(rows) == (21 if wire == "467" else 15)
    result = []
    position = 1
    for line, row in enumerate(rows, 1):
        for group_number, token in enumerate(row.split(), 1):
            letters = re.sub("[^A-Z?]", "", token)
            if not letters:
                continue
            end = position + len(letters) - 1
            result.append((line, group_number, token, letters, position, end))
            position = end + 1
    return result


def choices(groups):
    options = []
    for i, word in enumerate(groups):
        branch = [word]
        if i < len(groups) - 1:
            if len(word) == 7:
                assert word == "IJX?SZX"
                branch = [""]
            elif len(word) == 4:
                branch = [word[:j] + "?" + word[j:] for j in range(5)]
            elif len(word) in (6, 11):
                branch = [word[:j] + word[j + 1:] for j in range(len(word))]
            else:
                assert len(word) in (5, 10)
        options.append(branch)
    return options


def frame(options, branches):
    selections = iter(branches)
    output = [branch[next(selections)] if len(branch) > 1 else branch[0] for branch in options]
    assert next(selections, None) is None
    return output


def primary_input(wire, old):
    if wire == "467":
        # The original search retained the last five struck characters in g0
        # and selected their contiguous deletion in fv.
        source = "".join("?" + g if len(g) == 4 else g[1:] if len(g) == 11 else g[-5:] if len(g) == 7 else g
                         for g in old[:-1]) + old[-1]
        assert source == text("recovery/streams/6695g0to999.txt")
        assert source[295:300] == "X?SZX"
        return source[:295] + source[300:]
    source = "".join(g + "?" if len(g) == 4 else g[:5] if len(g) == 6 else g for g in old[:-1]) + old[-1]
    assert source == text("recovery/streams/6696g4.txt")
    return source


def fixed_data(wire):
    catalogue, stem, _, length, width, spec = SPECS[wire]
    rank = [int(x) for x in text(f"{FIT}/{stem}.key").split(",")]
    assert len(rank) == width
    ledger = reviewed_groups(wire)
    reviewed = [row[3] for row in ledger]
    old = text(f"{FIT}/{catalogue}.rows").upper().split()
    assert list(map(len, old)) == list(map(len, reviewed))
    assert "".join(old) == text(f"recovery/streams/{catalogue}original.txt")
    fitted = primary_input(wire, old)
    assert len(fitted) == length
    archival = project(fitted, rank)
    assert archival == text(f"{FIT}/{stem}.projection.txt")
    opts = choices(reviewed)
    chosen = frame(opts, spec)
    fit = "".join(chosen)
    assert fit == text(f"{COLL}/{wire}.fit.txt") and len(fit) == length
    post = project(fit, rank)
    assert post == text(f"{COLL}/{wire}.best.txt")
    assert [(str(j), a, b) for j, (a, b) in enumerate(zip(reviewed, chosen), 1)] == [
        tuple(row) for row in records(f"{COLL}/{wire}.trace.tsv")]
    return rank, ledger, fitted, archival, opts, chosen, post


@lru_cache(maxsize=1)
def derived():
    outputs, anchors = {}, {}
    for wire, (catalogue, stem, label, length, width, spec) in SPECS.items():
        rank, ledger, fitted, projection, options, chosen, post = fixed_data(wire)
        key = {
            "status": "provisional", "serial": wire, "catalogue": catalogue, "width": width,
            "modelled_length": length, "primary_job_label": label,
            "wire_block_for_each_plain_column_zero_based": rank,
            "fixed_rank_collation_choices_zero_based": spec,
        }
        group_ledger = [("line", "span_on_line", "ink_token", "literal", "first_slot", "last_slot"), *ledger]
        variable = [("span", "line", "span_on_line", "original", "preferred_branch_0based", "chosen", "all_branches_in_index_order")]
        branches = iter(spec)
        for i, ((line, number, _, group, _, _), opts, fit) in enumerate(zip(ledger, options, chosen), 1):
            if len(opts) > 1 or opts[0] != group:
                variable.append((i, line, number, group, next(branches) if len(opts) > 1 else 0,
                                 fit or "[excluded]", "|".join(value or "[excluded]" for value in opts)))
        assert next(branches, None) is None
        projection_changes = [("position", "primary", "fixed_rank_collation")]
        projection_changes.extend((i, a, b) for i, (a, b) in enumerate(zip(projection, post), 1) if a != b)
        found = []
        for literal in ANCHORS[wire]:
            p = projection.index(literal)
            found.append((p + 1, p + len(literal), literal))
        anchors[wire] = sorted(found)
        outputs.update({
            f"wires/{wire}-key.json": json.dumps(key, indent=2) + "\n",
            f"wires/{wire}-ink.txt": "".join(row[3] for row in ledger) + "\n",
            f"wires/{wire}-projection.txt": projection + "\n",
            f"evidence/{wire}-ink-groups.tsv": encode_tsv(group_ledger),
            f"evidence/{wire}-variable-groups.tsv": encode_tsv(variable),
            f"evidence/{wire}-projection-changes.tsv": encode_tsv(projection_changes),
        })
    reading = text(f"{READ}/READING.md.txt")
    for wire, suffix in (("467", "The missing clause"), ("468", "The grammar")):
        head = f"## {SPECS[wire][0]}, radiogram {wire}\n"
        section = reading.split(head, 1)[1].split("\n## ", 1)[0]
        russian, english = section.split("**Russian**\n", 1)[1].split("**English**\n", 1)
        english = english.split(f"\n\n{suffix}", 1)[0]
        intro = ("This editorial proposal follows the primary projection. The brackets and ellipses "
                 "mark uncertain passages. Other editorial letter repairs are recorded in the "
                 "[comparison by position](../evidence/frozen/reading/revised_spans.tsv).")
        outputs[f"wires/{wire}-reading-ru.md"] = f"# Radiogram {wire}, provisional Russian reading\n\n{intro}\n\n{russian.strip()}\n"
        outputs[f"wires/{wire}-translation.md"] = f"# Radiogram {wire}, provisional English rendering\n\n{intro}\n\n{english.strip()}\n"
    header = ("dispatch", "projection_first", "projection_last", "literal")
    outputs["evidence/anchors.tsv"] = encode_tsv([header, *((wire, *row) for wire, rows in anchors.items() for row in rows)])
    return outputs, anchors


def check():
    outputs, anchors = derived()
    for name, content in outputs.items():
        assert (HERE / name).read_bytes() == content.encode("utf-8"), name
    return anchors


def mechanical():
    for wire, anchors in check().items():
        rank, _, _, projection, *_ = fixed_data(wire)
        coded = {pos + 1: i for i, pos in enumerate(slots(len(projection), rank), 1)}
        for start, end, _ in anchors:
            cells = [(f"{wire}:{coded[p]}", projection[p - 1]) for p in range(start, end + 1)]
            yield f"{wire}:{start}", [cells]


def reading():
    return {f"{wire}:{start}": literal for wire, anchors in check().items() for start, _, literal in anchors}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--write-evidence", action="store_true")
    args = cli.parse_args()
    if args.write_evidence:
        for name, data in derived()[0].items():
            (HERE / name).write_bytes(data.encode("utf-8"))
    anchors = check()
    for wire, rows in anchors.items():
        _, ledger, fitted, primary, opts, chosen, best = fixed_data(wire)
        ink = "".join(row[3] for row in ledger)
        changed = sum(a != b for a, b in zip(primary, best))
        print(f"{wire}: {len(ledger)} diplomatic spans, {len(ink)} ink positions ({ink.count('?')} masks), "
              f"{len(fitted)} fitted cells, {changed} collation differences and {len(rows)} literal samples.")
