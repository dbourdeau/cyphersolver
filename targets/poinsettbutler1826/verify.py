"""Verify literal, mark, and adjacent-known-key outputs without modifying them."""
from argparse import ArgumentParser
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import runpy
import subprocess
import sys

here = Path(__file__).resolve().parent
replay = runpy.run_path(str(here / "replay.py"))
parser = ArgumentParser(description=__doc__)
parser.add_argument("--key", type=Path, default=replay["DEFAULT_KEY"])
args = parser.parse_args()
key = args.key.resolve()
assert sha256(key.read_bytes()).hexdigest() == "2ece5836416fc5ff3565c7b0ad13bddcfe2102a09e8af7e9732bf07dcca4d00c"


def run(script, *params):
    return subprocess.run([sys.executable, "-IB", str(here / script), *map(str, params)],
                          capture_output=True, check=True)


aggregate = run("replay.py", "--key", key).stdout
assert aggregate == (here / "WE028-lines.tsv").read_bytes()
table = list(csv.DictReader(aggregate.decode().splitlines(), delimiter="\t"))
counts = Counter()
for item in table:
    counts[item["document"]] += sum(not token.startswith("[") for token in item["groups"].split())
assert len(table) == 164
assert counts == {"poinsett60": 838, "poinsett154": 146, "poinsett184": 480, "butler177": 148}

for doc, count in counts.items():
    view = run("replay.py", "--key", key, "--document", doc).stdout
    assert view == (here / f"{doc}-literal.tsv").read_bytes()
    entries = list(csv.DictReader(view.decode().splitlines(), delimiter="\t"))
    assert entries == [item for item in table if item["document"] == doc]
    print(f"{doc}: {len(entries)} rows, {count} cipher positions")

mark_output = run("replay_no60_marks.py", "--key", key).stdout
assert mark_output == (here / "no60-mark-replay.tsv").read_bytes()
marks = {row["code"]: row for row in csv.DictReader(mark_output.decode().splitlines(), delimiter="\t")}
assert len(marks) == 12
values = replay["load_key"](key)
assert marks["1036vv"]["expanded"] + values["1385"].lower() + values["801"].lower() == "clothed"
assert marks["1049vv"]["expanded"] + values["716"].lower() + values["501"].lower() == "courage"
print("Twelve mark expansions reproduced, including the two double withdrawals.")

no2 = run("adjacent/check_no2.py", key)
assert no2.stdout == (here / "adjacent/no2-results.tsv").read_bytes()
assert no2.stderr == (here / "adjacent/no2-score.txt").read_bytes()
print("Butler No. 2: " + no2.stderr.decode().strip())
