"""Export the coordinate transcription after the last-line comparison."""
import csv
import sys
from collections import Counter

from sign_stream import components, read, stream


def transcription():
    baseline = dict(entry for line in stream(latest=True).values() for entry in line)
    parts = components(latest=True)
    parts["r8.26"] = ("lower_right_corner", "dots_left")
    parts["v8.1"] = ("upright_with_right_foot", "dots_below")
    parts["r20.4"] = ("left_open_curl", "none")
    parts["v10.4"] = ("double_looped_bar", "ticks_above")
    parts["r20.2"] = ("cup", "none")
    changes = {}
    for change in read("last-line-review.tsv"):
        ref = change["position"]
        if ref in changes:
            raise ValueError(f"Duplicate review at {ref}")
        changes[ref] = change
    for row in read("signs.tsv"):
        ref = f"{row['face']}{row['line']}.{row['position']}"
        if row["surface"] != "candidate" or ref not in baseline:
            continue
        family = baseline.pop(ref)
        x = row["x"]
        review = ""
        if change := changes.pop(ref, None):
            if family != change["prior"]:
                raise ValueError(f"Previous family at {ref} is {family}, expected {change['prior']}")
            family = change["revised"]
            if family == "omit":
                continue
            x = change["revised_x"] or x
            review = change["review"]
        base, mark = ("?", "?") if family == "?" else parts[family]
        yield (row["face"], row["line"], ref, x, row["y"], family, base, mark,
               row["certainty"], row["shape"], review)
    if changes or baseline:
        raise ValueError(f"Positions missing from source: {sorted(changes)} {sorted(baseline)}")


def main():
    rows = list(transcription())
    counts = Counter(row[5] for row in rows if row[5] != "?")
    singletons = [family for family, n in counts.items() if n < 2]
    if singletons:
        raise ValueError(f"Unpaired families: {singletons}")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("surface", "cipher_line", "source_position", "x", "y", "sign_family",
                     "base", "mark", "ledger_confidence", "source_observation", "review"))
    writer.writerows(rows)


if __name__ == "__main__":
    main()
