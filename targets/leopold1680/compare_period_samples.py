"""Compare 250-group samples without assigning any plaintext to Leopold's numbers."""
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
SIZE = 250


def signature(groups):
    certain = Counter(group for group in groups if "?" not in group)
    pair_count, triple_count = (
        Counter(parts for parts in zip(*(groups[i:] for i in range(length)))
                if all("?" not in group for group in parts))
        for length in (2, 3)
    )
    return (
        len(certain),
        sum(certain.values()),
        max(pair_count.values(), default=0),
        max(triple_count.values(), default=0),
    )


def summarize(name, documents):
    by_document = [
        [signature(groups[start:start + SIZE]) for start in range(len(groups) - SIZE + 1)]
        for groups in documents
    ]
    windows = [window for document in by_document for window in document]
    print(f"{name}: {len(windows)} overlapping windows in "
          f"{sum(len(groups) >= SIZE for groups in documents)} documents or passages")
    if not windows:
        print("  Available passage lengths:", [len(groups) for groups in documents])
        return
    for label, values in zip(
        ("distinct certain groups", "certain positions", "max pair count", "max triple count"),
        zip(*windows),
        strict=True,
    ):
        print(f"  {label}: min {min(values)}, median {median(values)}, max {max(values)}")
    hits = [sum(window[2] >= 6 for window in document) for document in by_document]
    print(f"  Windows with a pair occurring at least six times: {sum(hits)} "
          f"in {sum(count > 0 for count in hits)} documents or passages")


def main():
    source = HERE / "transcription.txt"
    leopold = [group for line in source.read_text().splitlines() if line[:1].isdigit()
               for group in line.partition(":")[2].split()]
    print("Leopold (distinct certain, certain positions, max pair, max triple):", signature(leopold))

    balbases = [
        [group for line in path.read_text().splitlines() if line.startswith("C:")
         for group in line[2:].split()]
        for path in sorted((HERE.parent / "balbases1677" / "tx").glob("R*.txt"))
    ]
    summarize("Balbases", balbases)

    passages = defaultdict(list)
    charles = HERE.parent / "charles1677" / "transcription_charles1677.tsv"
    with charles.open() as handle:
        reader = csv.DictReader((line for line in handle if not line.startswith("#")), delimiter="\t")
        for row in reader:
            passages[row["segment"]].extend(row["groups"].split("."))
    summarize("Charles XI", list(passages.values()))


if __name__ == "__main__":
    main()
