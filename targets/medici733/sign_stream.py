"""Write complete sign families or base shapes in manuscript order."""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def family_index(extended=False, *, latest=False):
    rows = [(r["exemplar"], r["checked_positions"].split()) for r in read("concordance.tsv")]
    if extended or latest:
        rows.extend((r["exemplar"], r["added_positions"].split()) for r in read("further-shapes.tsv"))
    if latest:
        rows.extend((r["exemplar"], r["added_positions"].split()) for r in read("folio-check.tsv"))
    index = {}
    for exemplar, positions in rows:
        if exemplar not in positions and index.get(exemplar) != exemplar:
            raise ValueError(f"Unlisted exemplar {exemplar}")
        for ref in positions:
            if ref in index:
                raise ValueError(f"Duplicate assignment at {ref}")
            index[ref] = exemplar
    if extended or latest:
        for change in read("revised-shapes.tsv"):
            pos, new = change["position"], change["revised_exemplar"]
            if index.get(pos) != change["prior_exemplar"] or index.get(new) != new:
                raise ValueError(f"Invalid reassignment at {pos}")
            index[pos] = new
    if latest:
        for join in read("line12-joins.tsv"):
            absorbed, retained = join["absorbed"], join["retained"]
            if index.pop(absorbed, "?") != join["old_absorbed"] or index.get(retained) != join["old_retained"]:
                raise ValueError(f"Join conflicts with earlier readings at {absorbed} and {retained}")
            exemplar = join["new_retained"]
            if index.get(exemplar) != exemplar:
                raise ValueError(f"Unknown exemplar for {retained}")
            index[retained] = exemplar
        # The upright in the apparent right-terminal bar at r7.10 is on the verso.
        if index.pop("r7.10") != "r18.14":
            raise ValueError("Unexpected prior classification of r7.10")
    return index


def components(*, latest=False):
    result = {}
    rows = read("mark_trial/components.tsv") + read("further-shapes.tsv")
    if latest:
        rows.extend(read("folio-check.tsv"))
    for row in rows:
        value = row["base"], row["mark"]
        if result.setdefault(row["exemplar"], value) != value:
            raise ValueError(f"Inconsistent components at {row['exemplar']}")
    return result


def stream(extended=False, *, latest=False):
    index = family_index(extended, latest=latest)
    absorbed = {row["absorbed"] for row in read("line12-joins.tsv")} if latest else set()
    if latest:
        # The apparent box at r7.9 is the reflected v7.22, with no separate recto body.
        # At v7.20 the reflected cups of r7.11 overlap the same stroke as v7.21.
        absorbed.update(("r7.9", "v7.20"))
    lines = defaultdict(list)
    for row in read("signs.tsv"):
        if row["surface"] == "candidate":
            face, line, position = row["face"], row["line"], row["position"]
            ref = f"{face}{line}.{position}"
            if ref in absorbed:
                absorbed.remove(ref)
                continue
            lines[face, line].append((ref, index.pop(ref, "?")))
    if absorbed:
        raise ValueError(f"Removed positions outside the foreground ledger: {sorted(absorbed)}")
    if index:
        raise ValueError(f"Assignments outside the foreground ledger: {list(index)}")
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended", action="store_true", help="include the later manuscript checks")
    parser.add_argument("--latest", action="store_true", help="include the cross-face curl and subsequent folio checks")
    parser.add_argument("--bases", action="store_true", help="output base shapes from the extended ledger")
    args = parser.parse_args()
    parts = components(latest=args.latest) if args.bases else {}
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("face", "line", "bases" if args.bases else "signs"))
    for (face, line), entries in stream(args.extended or args.bases, latest=args.latest).items():
        forms = [parts[e][0] if args.bases and e != "?" else e for _, e in entries]
        writer.writerow((face, line, " ".join(forms)))


if __name__ == "__main__":
    main()
