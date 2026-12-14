"""Replay the three prior SALAMBO orders using the original fixed-order control budget."""
import argparse
from array import array
import csv
import hashlib
import json
from pathlib import Path
from random import Random
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent
SAMPLES = 999

def readout(wire, order):
    plain = [""] * len(wire)
    positions = (i for col in order for i in range(col, len(wire), len(order)))
    for char, position in zip(wire, positions):
        plain[position] = char
    return "".join(plain)

def score(text, table):
    index = run = total = count = 0
    for char in text:
        if char == "?":
            index = run = 0
            continue
        index = (index * 26 + ord(char) - ord("a")) % (26**4)
        run += 1
        if run >= 4:
            count += 1
            total += table[index]
    return total / count

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("checkout", type=Path)
    cli.add_argument("work", type=Path)
    args = cli.parse_args()
    upstream = args.checkout.resolve() / "targets"
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    table_path = work / "prior-llr.bin"
    subprocess.run([sys.executable, "-IB", str(HERE / "prior_model.py"),
                    str(upstream / "stomoniakov1921"), str(table_path)], check=True)
    assert hashlib.sha256(table_path.read_bytes()).hexdigest() == (
        "6a7c3c118984355e48ec64aae52f876890e91bee64d8a63af2c54f9c5047a15f"
    )
    table = array("f")
    with table_path.open("rb") as stream:
        stream.seek(table.itemsize * (26 + 26**2 + 26**3))
        table.fromfile(stream, 26**4)

    related = upstream / "kopp1920"
    orders = json.loads((related / "keys.json").read_text())
    orders["6645"] = json.loads((related / "frozen" / "key.json").read_text())
    rng = Random(67086897)
    # The original multiwire batch consumed one positive and two VIOLET controls first.
    # A shuffle consumes the same RNG state irrespective of the incoming permutation.
    precedents = list(range(18))
    for _ in range(3 * SAMPLES):
        rng.shuffle(precedents)

    with (FROZEN / "prior-key-transfers.tsv").open(newline="") as stream:
        expected = list(csv.DictReader(stream, delimiter="\t"))
    assert len(expected) == 12
    for row in expected:
        order = orders[row["order_source"]]["readout_order_zero_based"]
        wire = (FROZEN / (row["input"].removeprefix("6897.") + ".txt")).read_text().strip().lower()
        plain = readout(wire, order)
        assert "".join(plain[col::len(order)] for col in order) == wire
        observed = score(plain, table)
        shuffled = order.copy()
        null = []
        for _ in range(SAMPLES):
            rng.shuffle(shuffled)
            null.append(score(readout(wire, shuffled), table))
        p = (1 + sum(value >= observed for value in null)) / (SAMPLES + 1)
        assert (len(order), len(wire)) == (int(row["width"]), int(row["cells"]))
        assert (f"{observed:.5f}", f"{max(null):.5f}", f"{p:.3f}") == (
            row["mean_llr4"], row["null_max"], row["empirical_p"]
        ), row
        assert p > .001
    print("Reproduced all 12 earlier transfer comparisons. None meets p <= 0.001.")

if __name__ == "__main__":
    main()
