"""Compare every independent source cell and replay the published C4 stencil."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import unicodedata

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("grid", type=Path)
parser.add_argument("key", type=Path)
parser.add_argument("prior_replay", type=Path)
parser.add_argument("out", type=Path)
args = parser.parse_args()

rows = [line.split() for line in args.grid.read_text().splitlines()]
key_rows = [line.split("\t") for line in args.key.read_text().splitlines() if line.startswith("R")]
assert len(rows) == len(key_rows) == 20
assert all(len(row) == 20 for row in rows)
assert all(row[0] == f"R{r:02}" and len(row) == 21 for r, row in enumerate(key_rows, 1))
mask = {(r, c): int(p) for r, row in enumerate(key_rows, 1) for c, p in enumerate(row[1:], 1)}
assert Counter(mask.values()) == dict.fromkeys(range(4), 100)
with args.prior_replay.open() as prior_file:
    prior_rows = list(csv.DictReader(prior_file, delimiter="\t"))
prior = {(int(row["row"]), int(row["column"])): row for row in prior_rows}
assert len(prior_rows) == len(prior) == 400
assert prior.keys() == mask.keys()


def bare(token):
    return token.rstrip("?")


def fold(token):
    normalized = unicodedata.normalize("NFKD", bare(token).casefold().replace("ł", "l"))
    return "".join(char for char in normalized if char.isascii() and char.isalpha())


def category(cold, earlier):
    if bare(cold) == bare(earlier):
        return "exact"
    if fold(cold) == fold(earlier):
        return "case/accent/marks"
    return "different"


counts = Counter()
certainties = Counter()
streams = []
with args.out.open("w") as output:
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(("row", "col", "pass", "index_in_pass", "cold", "earlier", "earlier_source", "agreement", "cold_uncertain"))
    for pass_id in (3, 0, 2, 1):
        stream = []
        earlier_stream = []
        for (r, c), label in mask.items():
            if label != pass_id:
                continue
            earlier = prior[r, c]
            assert int(earlier["pass"]) == label, (r, c, label, earlier)
            cold = rows[r - 1][c - 1]
            token = earlier["token"]
            stream.append(cold)
            earlier_stream.append(token)
            agree = category(cold, token)
            counts[pass_id, agree] += 1
            uncertain = cold.endswith("?")
            certainties[uncertain, agree] += 1
            writer.writerow((r, c, label, len(stream), cold, token, earlier["source"], agree, int(uncertain)))
        streams.append((pass_id, stream, earlier_stream))

for pass_id, stream, earlier_stream in streams:
    print(f"Pass {pass_id}:", dict((k, v) for (p, k), v in counts.items() if p == pass_id))
    print("Cold:   ", "".join(stream))
    print("Earlier:", "".join(earlier_stream))
print("Across passes:", {k: sum(counts[p, k] for p in range(4)) for k in ("exact", "case/accent/marks", "different")})
for uncertain in (False, True):
    print("Cold marked uncertain" if uncertain else "Cold unmarked",
          {k: v for (q, k), v in certainties.items() if q == uncertain})
