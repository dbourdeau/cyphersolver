"""Check all saved scores and independently replay the exhaustive fixed-order offsets."""
import argparse
from array import array
import csv
from hashlib import sha256
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
RADIX = 27
MASK = RADIX**3 - 1


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream, delimiter="\t"))


def objective(plain, table):
    state = MASK
    score = 0.0
    for char in plain:
        index = state * RADIX + (26 if char == "?" else ord(char) - ord("A"))
        score += table[index]
        state = index % RADIX**3
    return score / len(plain)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, help="hash-matched model binary")
    parser.add_argument("offset_output", type=Path, help="path for regenerated fixed-offset TSV")
    args = parser.parse_args()
    model = args.model.read_bytes()
    assert sha256(model).hexdigest() == (HERE / "model-hash.txt").read_text().split()[0]
    weights = array("f")
    weights.frombytes(model)
    assert sys.byteorder == "little" and len(weights) == RADIX**4
    replay = runpy.run_path(str(TARGET / "replay.py"))
    wire, projection, _, order = replay["verified"]()
    project = replay["project"]
    fitted = None
    for name, count in (("next6702", 48), ("slide", 28), ("slidefull", 40)):
        trials = read(name + ".tsv")
        assert len(trials) == count and {row[0] for row in trials} == {"6702ink"}
        for row in trials:
            assert abs(objective(row[5], weights) - float(row[3])) < 0.000006
        best = max((row for row in trials if row[1] == "0"), key=lambda row: float(row[3]))
        control = max(float(row[3]) for row in trials if row[1] != "0")
        print(f"{name}: best trial 0 {best[3]} at width {best[2]}; best shuffled fit {control}")
        if name == "slidefull":
            fitted = best
            assert {int(row[1]) for row in trials} == set(range(40))
            assert best[5:] == [projection, "260"] and control == -0.0453066
    assert fitted is not None and fitted[4] == ",".join(map(str, order))
    values = []
    for offset in range(len(wire) + 1):
        modeled = wire[:offset] + "?" * 5 + wire[offset:]
        plain, _ = project(modeled, order)
        values.append((objective(plain, weights), offset, plain))
    values.sort(reverse=True)
    rebuilt = "".join(f"{score:.7f}\t{offset}\t{plain}\n" for score, offset, plain in values)
    assert rebuilt.encode("ascii") == (HERE / "offset6702.tsv").read_bytes()
    args.offset_output.write_bytes(rebuilt.encode("ascii"))
    assert values[0][1] == 258
    assert next(offset for _, offset, _ in values if offset % 5 == 0) == 260
    shared = sum(len(set(column)) == 1 for column in zip(*(row[2] for row in values[:5])))
    assert shared == 523
    unfilled, _ = project(wire, order)
    print(f"Fixed rank without insertion: {objective(unfilled, weights):.7f}")
    print(f"{len(values)} offsets reproduced; top five share {shared}/{len(projection)} cells")


if __name__ == "__main__":
    main()
