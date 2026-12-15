"""Compare the image-only reading to the editorial transcription under issue #1764."""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def table(path):
    with path.open(encoding="utf-8") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def alignment(reference, reader, match):
    """Diagonal, reference-only, reader-only tie order, on traceback from the end."""
    rows, cols = len(reference), len(reader)
    costs = [list(range(cols + 1))]
    for i, left in enumerate(reference, 1):
        row = [i]
        for j, right in enumerate(reader, 1):
            row.append(min(costs[i-1][j-1] + (not match(left, right)),
                           costs[i-1][j] + 1, row[j-1] + 1))
        costs.append(row)
    pairs = []
    i, j = rows, cols
    while i or j:
        if i and j and costs[i][j] == costs[i-1][j-1] + (not match(reference[i-1], reader[j-1])):
            i -= 1
            j -= 1
            pairs.append((reference[i], reader[j]))
        elif i and costs[i][j] == costs[i-1][j] + 1:
            i -= 1
        else:
            j -= 1
    return costs[rows][cols], pairs[::-1]


def first_choice(token):
    return token.strip("?[]").split("|", 1)[0].strip("?")


def scored(ref_rows, raw_rows, key):
    rows = [[first_choice(t) for t in row if t not in {":", "/"}] for row in raw_rows]
    counts = defaultdict(Counter)
    for ref, reader in zip(ref_rows[:7], rows[:7]):
        _, pairs = alignment(ref, reader, lambda x, y: x.isascii() and x.isdigit() and x == y)
        for left, right in pairs:
            if right:
                counts[right][left] += 1
    lookup = {}
    for label, choices in counts.items():
        top = choices.most_common(2)
        if len(top) == 1 or top[0][1] > top[1][1]:
            lookup[label] = top[0][0]
    def agrees(x, y):
        return x is not None and y is not None and x != "?" and y != "?" and x == y

    results = []
    for ref, reader in zip(ref_rows[7:], rows[7:]):
        mapped = [lookup.get(x) for x in reader]
        sign_errors, _ = alignment(ref, mapped, agrees)
        letter_errors, _ = alignment([key[x] for x in ref], [key.get(x) for x in mapped], agrees)
        results.append((len(ref), len(reader), mapped.count(None), sign_errors, letter_errors))
    return rows, lookup, results


def main():
    ref_rows = [r["reviewed_groups"].split() for r in table(HERE.parent / "decipherment.tsv")
                if r["folio_line"].startswith("179v.")]
    key = {r["label"]: r["working_value"] for r in table(HERE.parent / "key.tsv")}
    with (HERE / "reader.tsv").open(encoding="utf-8") as f:
        records = list(csv.reader(f, delimiter="\t"))
    assert len(ref_rows) == len(records) == 14 and all(len(r) == 2 for r in records)
    assert [int(re.search(r"\d+$", r[0]).group()) for r in records] == list(range(1, 15))
    raw = [r[1].split() for r in records]
    rows, lookup, results = scored(ref_rows, raw, key)
    print("line\treference\treader_raw\treader_scored")
    for i, (ref, inp, row) in enumerate(zip(ref_rows, raw, rows), 1):
        print(i, len(ref), len(inp), len(row), sep="\t")
    print("\nline\treference\treader\tabstained\tsign_edits\tletter_edits")
    for i, result in enumerate(results, 8):
        print(i, *result, sep="\t")
    denom = sum(max(r[0], r[1]) for r in results)
    for column, name in ((3, "Sign"), (4, "Key-value")):
        distance = sum(r[column] for r in results)
        print(f"{name} agreement: {denom-distance}/{denom} = {1-distance/denom:.2%}")
    print("Held-out abstentions:", sum(r[2] for r in results))
    print("\nreader_label\tmapped_label")
    for name, label in sorted(lookup.items()):
        print(name, label, sep="\t")


if __name__ == "__main__":
    main()
