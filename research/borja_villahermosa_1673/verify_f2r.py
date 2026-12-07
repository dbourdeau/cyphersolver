"""Rebuild the 1678 keys in sequence and replay two windows on 1673 f. 2r."""
import csv
import hashlib
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BASE_HASH = "b3e1e5d603bddec0747188ce07206c3a52a11e13a41048bb2d20baf55098daaf"
STAGES = (
    (62, "3a96943e9f098255114dc34eee052854a5b361b39483a033d765def5ee3bdcc2", (83, 108, 48, 1)),
    (69, "c6d48d13ddc14b77673a53dcd1ef9f9a37548eb5e353aa31efc5dbb11415119e", (39, 45, 20, 0)),
)


def rows(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def extend(key, evidence):
    for row in evidence:
        groups = list(map(int, row["groups"].split()))
        values = row["units"].split()
        assert len(groups) == len(values), row
        for group, value in zip(groups, values):
            assert key.get(group, value) == value, (group, row)
            key[group] = value


def replay(key, original, passage):
    mapped = total = baseline = doubtful = 0
    for row in passage:
        reading = []
        for unit in re.findall(r"<[^>]+>|\{[^}]+\}|\S+", row["units"]):
            if unit.isdecimal():
                group = int(unit)
                mapped += group in key
                baseline += group in original
                total += 1
                reading.append(key.get(group, f"[{group}]"))
            elif unit.endswith("?") and unit[:-1].isdecimal():
                doubtful += 1
                reading.append(f"[{unit}]")
            else:
                assert (unit.startswith("<") and unit.endswith(">")) or (
                    unit.startswith("{") and unit.endswith("}")
                ), unit
                reading.append(unit)
        print(row["line"], "·".join(reading))
    return mapped, total, baseline, doubtful


def main():
    filename = "expanded_1678_key.tsv"
    assert hashlib.sha256((HERE / filename).read_bytes()).hexdigest() == BASE_HASH
    original = {int(row["group"]): row["value"] for row in rows(filename)}
    key = original.copy()
    evidence = rows("f2r_1678_alignments.tsv")
    transcription = rows("f2r_transcription.tsv")
    for size, digest, expected in STAGES:
        extend(key, (row for row in evidence if int(row["stage"]) == size))
        canonical = "group\tvalue\n" + "".join(
            f"{group}\t{value}\n" for group, value in sorted(key.items())
        )
        assert len(key) == size and hashlib.sha256(canonical.encode()).hexdigest() == digest
        passage = [row for row in transcription if int(row["stage"]) == size]
        actual = replay(key, original, passage)
        assert actual == expected, actual
        mapped, total, baseline, doubtful = actual
        print(f"{size} values cover {mapped}/{total} numeral positions "
              f"(original table {baseline}/{total}, doubtful excluded {doubtful}).")


if __name__ == "__main__":
    main()
