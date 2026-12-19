#!/usr/bin/env python3
"""Replay the published Receptari digit key and account for each scoped position."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "digit-key.tsv and local-key.tsv (§992 checked slots)",
           "transcription": "transcription.txt", "reading": "decryption.txt"}
OUTSIDE_SCOPE = "possible_clear"
ACCEPTED = {"exact", "variant"}
FIELDS = (
    "page", "entry", "section", "line", "position", "slot", "observed", "state",
    "overlap", "basis", "note",
)


def read_tsv(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def key_values():
    rows = read_tsv("digit-key.tsv")
    result = {row["glyph"]: row["letter"] for row in rows}
    if len(rows) != len(result) or set(result) != set("012345678"):
        raise ValueError("The published digit key must contain 0 through 8 once each")
    return result


def local_overrides():
    rows = read_tsv("local-key.tsv")
    result = {row["glyph"]: row["letter"] for row in rows}
    if len(rows) != 2 or result != {"7": "n", "8": "m"}:
        raise ValueError("The local 7/8 exchange changed")
    return result


def scope_rows():
    rows = read_tsv("scope.tsv")
    seen = set()
    for row in rows:
        location = tuple(row[key] for key in FIELDS[:5])
        if location in seen:
            raise ValueError(f"Repeated physical location {location}")
        seen.add(location)
        if row["state"] in ACCEPTED and ("?" in row["observed"] or not row["observed"]):
            raise ValueError(f"An uncertain glyph was marked exact at {location}")
        if row["state"] == "variant" and (row["entry"] != "992" or row["page"] not in {"503", "504", "505"}):
            raise ValueError(f"Local key assigned outside entry 992 at {location}")
    return rows


def scoped_slots(rows):
    slots = defaultdict(list)
    for row in rows:
        if row["state"] != OUTSIDE_SCOPE:
            slots[row["slot"]].append(row)
    return slots


def accepted(slots):
    return [rows[0] for rows in slots.values() if len(rows) == 1 and rows[0]["state"] in ACCEPTED]


def units(rows, digits):
    result = []
    for row in rows:
        for glyph in row["observed"]:
            if glyph == "?":
                result.append((glyph, None))
            elif glyph in digits:
                result.append((glyph, digits[glyph]))
            else:
                result.append((None, glyph))
    return result


def literal(rows, digits):
    return "".join(part if part is not None else "?" for _, part in units(rows, digits))


def key_for(rows, digits, local):
    return local if len(rows) == 1 and rows[0]["state"] == "variant" else digits


def exact_value(rows, digits, local):
    if len(rows) == 1 and rows[0]["state"] in ACCEPTED:
        return literal(rows, key_for(rows, digits, local))
    return "#"


def label_slots(slots):
    result = defaultdict(list)
    for rows in slots.values():
        row = rows[0]
        label = "/".join((row["page"], row["entry"], row["section"], row["line"]))
        result[label].append(rows)
    return result


def mechanical():
    digits = key_values()
    local = {**digits, **local_overrides()}
    slots = scoped_slots(scope_rows())
    return [(label, [units(rows, key_for(rows, digits, local))]) for label, rows in slots.items()]


def reading():
    # Keep each word slot aligned to itself. A hole in the excerpts must not
    # borrow clear letters or digits from the following sampled group.
    by_line = label_slots(scoped_slots(scope_rows()))
    lines = (ROOT / SOURCES["reading"]).read_text(encoding="utf-8").splitlines()
    if lines[::2] != ["# " + label for label in by_line] or len(lines) != 2 * len(by_line):
        raise ValueError("The saved reading has a different set of line labels")
    result = {}
    for groups, line in zip(by_line.values(), lines[1::2]):
        values = line.split()
        if len(groups) != len(values):
            raise ValueError("The saved reading has a different number of word slots")
        result.update((group[0]["slot"], value) for group, value in zip(groups, values))
    return result


def summarize(rows, slots):
    chosen = accepted(slots)
    pages = {}
    for page in dict.fromkeys(row["page"] for row in rows):
        p_rows = [row for row in rows if row["page"] == page]
        p_slots = scoped_slots(p_rows)
        exact = len(accepted(p_slots))
        pages[page] = {
            "cipher_runs": sum(row["state"] != OUTSIDE_SCOPE for row in p_rows),
            "slots": len(p_slots),
            "exact": exact,
            "holes": len(p_slots) - exact,
        }
    return {
        "review_rows": len(rows),
        "cipher_runs": sum(row["state"] != OUTSIDE_SCOPE for row in rows),
        "excluded_possible_clear": sum(row["state"] == OUTSIDE_SCOPE for row in rows),
        "cipher_word_slots": len(slots),
        "strict_exact": len(chosen),
        "strict_published_key": sum(row["state"] == "exact" for row in chosen),
        "strict_local_key": sum(row["state"] == "variant" for row in chosen),
        "holes": len(slots) - len(chosen),
        "physical_class_counts": dict(sorted(Counter(row["state"] for row in rows).items())),
        "exact_overlap_flags": dict(sorted(Counter(row["overlap"] for row in chosen).items())),
        "pages": pages,
    }


def outputs():
    digits = key_values()
    rows = scope_rows()
    slots = scoped_slots(rows)
    by_line = label_slots(slots)
    local = {**digits, **local_overrides()}
    controls = Counter((row["page"], row["glyphs"]) for row in read_tsv("evidence/late-controls.tsv")
                       if row["entry"] == "992" and row["context"] != "unresolved")
    index = {row['slot']:row for row in rows}
    # Keep the original test intact. The later ending doubts exclude two
    # of its controls from the exact count, even though 8 itself is clear.
    del controls[("503", "85y")]
    del controls[("504", "p65810")]
    for decision in read_tsv("evidence/reinspection.tsv"):
        row = index[decision["slot"]]
        signs = decision["observed"]
        assert row["observed"] == signs and row["entry"] == "992"
        assert signs.translate(str.maketrans(digits)) == decision["published"]
        assert signs.translate(str.maketrans(local)) == decision["local"]
        assert (row["state"] == "variant") == (decision["counted"] == "1")
        if decision["counted"] == "1":
            controls[(row["page"], signs)] += 1
    variants = Counter((row["page"], row["observed"]) for row in rows if row["state"] == "variant")
    if variants != controls:
        raise ValueError("An accepted local mapping lies outside the checked image controls")
    ctext = []
    ptext = []
    for label, line in by_line.items():
        ctext.append("# " + label)
        ctext.append(" ".join("+".join(row["observed"] for row in group) for group in line))
        ptext.append("# " + label)
        ptext.append(" ".join(exact_value(group, digits, local) for group in line))
    return {
        "transcription.txt": "\n".join(ctext) + "\n",
        "decryption.txt": "\n".join(ptext) + "\n",
        "counts.json": json.dumps(summarize(rows, slots), indent=2, ensure_ascii=False) + "\n",
    }


def compare_late_controls(digits):
    controls = read_tsv("evidence/late-controls.tsv")
    alternative = {**digits, **local_overrides()}
    results = defaultdict(Counter)
    for row in controls:
        glyphs = row["glyphs"]
        printed = glyphs.translate(str.maketrans(digits))
        exchanged = glyphs.translate(str.maketrans(alternative))
        if (printed, exchanged) != (row["published"], row["exchanged"]):
            raise ValueError(f"Late-image comparison does not replay at {row['location']}")
        if row["context"] != "unresolved":
            count = results[row["entry"]]
            count["examples"] += 1
            count["published"] += printed == row["context"]
            count["exchange"] += exchanged == row["context"]
    if results["992"] != {"examples": 15, "published": 0, "exchange": 15}:
        raise ValueError("The recorded late-image comparison changed")
    for entry, count in results.items():
        print(f"No. {entry} selected 7/8 examples: published {count['published']}/"
              f"{count['examples']}; local exchange {count['exchange']}/{count['examples']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the three derived text files")
    args = parser.parse_args()
    generated = outputs()
    for name, content in generated.items():
        path = ROOT / name
        if args.write:
            path.write_bytes(content.encode("utf-8"))
        elif path.read_bytes() != content.encode("utf-8"):
            raise SystemExit(f"Literal replay differs from {name}")
    compare_late_controls(key_values())
    counts = json.loads(generated["counts.json"])
    print(f'{counts["strict_exact"]}/{counts["cipher_word_slots"]} exact scoped slots; '
          f'{counts["cipher_runs"]} cipher runs; {counts["holes"]} holes '
          f'({counts["strict_published_key"]} printed table, {counts["strict_local_key"]} local variant)')


if __name__ == "__main__":
    main()
