"""Compare the seven geographic name spans to the TopUrbi index of Alcedo."""
import argparse
import csv
import re
from pathlib import Path
from xml.etree import ElementTree

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def place_names(index, volumes=None):
    names = set()
    ids = set()
    types = ("Toponym", "Referral", "Correction") if volumes else ("Toponym", "Referral")
    with index.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            if row["entrytype"] not in types:
                continue
            ids.add(row["entry_id"])
            name = row["normname"]
            if volumes:
                names.update(normalize(w) for w in re.findall(r"[^\W\d_]+", name))
            elif name.isalpha():
                names.add(normalize(name))
    for volume in volumes or ():
        for entry in ElementTree.parse(volume).iterfind(".//{*}entry"):
            if entry.get("{http://www.w3.org/XML/1998/namespace}id") not in ids:
                continue
            for orth in entry.findall("./{*}form/{*}orth"):
                form = "".join(orth.itertext())
                names.update(normalize(w) for w in re.findall(r"[^\W\d_]+", form))
    return names


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", type=Path, help="TopUrbi input/entry-meta.csv")
    parser.add_argument("--volumes", nargs=5, type=Path, metavar="XML",
                        help="add components and printed headwords and aliases from all five TEI volumes")
    args = parser.parse_args()
    names = place_names(args.index, args.volumes)
    words = rows("word_alignment.tsv")
    starts = {52, 115, 297, 321, 417, 487, 492}
    signs = [s for row in rows("decipherment.tsv") for s in row["reviewed_groups"].split()]
    evidence = sign_evidence(signs, [w for w in words if int(w["first"]) not in starts])

    print(f"{len(names)} distinct normalized names")
    for word in words:
        start, end = int(word["first"]), int(word["last"])
        if start not in starts:
            continue
        pattern, _ = pattern_at(signs, evidence, start, end)
        costs = {name: distance(pattern, name) for name in names}
        best, second = sorted(set(costs.values()))[:2]
        matches = sorted(name for name, score in costs.items() if score == best)
        print(f"{start}-{end} {pattern} cost={best} next={second} {', '.join(matches)}")


if __name__ == "__main__":
    main()
