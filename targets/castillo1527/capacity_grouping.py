"""Test local grouping changes in the ship's capacity and prepare solver inputs."""
import argparse
import csv
from pathlib import Path

from capacity_check import outside_reading
from replay import rows


def compatible(pattern, phrase):
    return len(pattern) == len(phrase) and all(
        p == "?" or p == letter for p, letter in zip(pattern, phrase)
    )


def ids(tokens):
    labels = {s: i for i, s in enumerate(dict.fromkeys(tokens))}
    return [labels[s] for s in tokens]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory for experimental TSVs")
    args = parser.parse_args()
    lines = [(r["folio_line"], r["reviewed_groups"].split()) for r in rows("decipherment.tsv")]
    signs = [s for _, line in lines for s in line]
    pattern = outside_reading(signs, rows("word_alignment.tsv"), 186, 201)
    for phrase in ("quinzetoneladas", "quincetoneladas"):
        for width, replacement in [(1, ""), (2, "?")]:
            starts = [186 + i for i in range(len(pattern) - width + 1)
                      if compatible(pattern[:i] + replacement + pattern[i + width:], phrase)]
            print(phrase, "omit" if width == 1 else "join to next", starts)

    args.directory.mkdir(parents=True, exist_ok=True)
    variants = {"join": (9, 11, ["jointA"]), "drop191": (10, 11, []),
                "drop190": (9, 10, []), "join191": (10, 12, ["jointB"])}
    assert lines[10][0] == "179r.11" and lines[10][1][9:12] == ["tinyCross", "3", "ff"]
    assert signs.count("tinyCross") == 1
    streams = {}
    for name, (start, stop, replacement) in variants.items():
        tokens = []
        with (args.directory / f"{name}.tsv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter="\t", lineterminator="\n")
            writer.writerow(["folio_line", "signs"])
            for label, line in lines:
                if label == "179r.11":
                    line = line[:start] + replacement + line[stop:]
                writer.writerow([label, " ".join(line)])
                tokens.extend(line)
        streams[name] = ids(tokens)
    assert streams["join"] == streams["drop191"]
    print("Identical solver input after relabelling:", len(streams["join"]), "positions")


if __name__ == "__main__":
    main()
