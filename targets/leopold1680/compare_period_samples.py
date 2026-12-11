"""Compare 250-group samples without assigning any plaintext to Leopold's numbers."""
import csv
import json
import re
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path
from statistics import median

from check_candidates import read_strokes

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


def omission_windows(groups):
    exact = defaultdict(list)
    for start in range(len(groups) - 4):
        span = tuple(groups[start:start + 5])
        if all("?" not in token for token in span):
            exact[span].append(start)

    windows = defaultdict(set)
    for start in range(len(groups) - 5):
        span = tuple(groups[start:start + 6])
        if any("?" in token for token in span):
            continue
        for offset in range(1, 5):
            shortened = span[:offset] + span[offset + 1:]
            occurrences = exact.get(shortened, ())
            for other in occurrences:
                if start - 4 <= other <= start + 5:
                    continue
                first = min(start, other)
                last = max(start + 5, other + 4)
                for window in range(max(0, last - SIZE + 1),
                                    min(first, len(groups) - SIZE) + 1):
                    existing = (bisect_left(occurrences, window + SIZE - 4)
                                - bisect_left(occurrences, window))
                    if existing < 2:
                        windows[start + offset + 1].add(window)
    return windows


def balbases_examples(documents):
    key_path = HERE.parent / "balbases1677" / "key.json"
    key = json.loads(key_path.read_text())
    for name, groups in documents.items():
        repeated = set()
        for start in range(len(groups) - SIZE + 1):
            window = groups[start:start + SIZE]
            counts = Counter(zip(window, window[1:]))
            repeated.update(pair for pair, count in counts.items()
                            if count >= 6 and all("?" not in group for group in pair))
        for pair in sorted(repeated):
            print(name, " ".join(pair), [key.get(group) for group in pair])
            for i, adjacent in enumerate(zip(groups, groups[1:])):
                if adjacent == pair:
                    context = groups[max(0, i - 4):i + 7]
                    print(f"  {i + 1}: {' '.join(key.get(group, f'[{group}]') or '·' for group in context)}")


def dorffler_examples():
    directory = HERE.parent / "dorffler1682"
    for path in sorted(directory.rglob("transcription_*.txt")):
        # Keep line-wrap adjacencies, but break at clear text, uncertain
        # fragments and blank lines between manuscript pages.
        pairs = Counter()
        singles = Counter()
        previous = None
        for line in path.read_text().splitlines():
            if "|" not in line:
                previous = None
                continue
            tokens = line.partition("|")[2]
            for token in re.findall(r"\{[^}]*\}|[^.\s]+", tokens):
                if not token.isdecimal():
                    previous = None
                    continue
                singles[token] += 1
                if previous is not None:
                    pairs[previous, token] += 1
                previous = token
        print(path.relative_to(directory), "62 / 39 / 62 39 counts:",
              singles["62"], singles["39"], pairs["62", "39"])
        print("  Most frequent pairs:", pairs.most_common(5))


def summarize_null_runs(documents):
    key = json.loads((HERE.parent / "balbases1677" / "key.json").read_text())
    strokes = read_strokes()
    # Treat the two crops as separate stretches. The omitted middle of the
    # folio cannot establish adjacency between the crops.
    opening = [mark for line in range(1, 7) for mark in strokes[line]]
    closing = strokes[20]
    for label, marks in (("opening", opening), ("closing", closing)):
        longest = max(len(list(run)) for crossed, run in groupby(marks) if crossed == "x")
        print(f"Prague {label}: {marks.count('x')}/{len(marks)} crossed; longest run {longest}")
    for name, groups in documents.items():
        longest = max((len(list(run)) for null, run in groupby(
            groups, key=lambda group: key.get(group) == ""
        ) if null), default=0)
        count = sum(key.get(group) == "" for group in groups)
        print(f"Balbases {name}: {count}/{len(groups)} listed nulls; longest run {longest}")


def main():
    source = HERE / "transcription.txt"
    leopold = [group for line in source.read_text().splitlines() if line[:1].isdigit()
               for group in line.partition(":")[2].split()]
    print("Leopold (distinct certain, certain positions, max pair, max triple):", signature(leopold))

    balbases = {
        path.stem: [group for line in path.read_text().splitlines() if line.startswith("C:")
         for group in line[2:].split()]
        for path in sorted((HERE.parent / "balbases1677" / "tx").glob("R*.txt"))
    }
    summarize("Balbases", list(balbases.values()))
    balbases_examples(balbases)
    summarize_null_runs(balbases)

    passages = defaultdict(list)
    charles = HERE.parent / "charles1677" / "transcription_charles1677.tsv"
    with charles.open() as handle:
        reader = csv.DictReader((line for line in handle if not line.startswith("#")), delimiter="\t")
        for row in reader:
            passages[row["segment"]].extend(row["groups"].split("."))
    summarize("Charles XI", list(passages.values()))
    balbases_key = json.loads((HERE.parent / "balbases1677" / "key.json").read_text())
    for label, documents in (
        ("Leopold", {"Prague": leopold}),
        ("Balbases", balbases),
        ("Charles XI", passages),
    ):
        hits = []
        for name, groups in documents.items():
            by_position = omission_windows(groups)
            if not by_position:
                continue
            hits.append((name, len(set().union(*by_position.values()))))
            print(f"{name} omission positions (position, group, windows):",
                  [(position, groups[position - 1], len(windows))
                   for position, windows in sorted(by_position.items())])
            if label == "Balbases":
                by_reading = defaultdict(set)
                for position, windows in by_position.items():
                    by_reading[balbases_key.get(groups[position - 1])].update(windows)
                print(f"{name} windows by omitted key reading:",
                      {reading: len(windows) for reading, windows in by_reading.items()})
        total = sum(max(0, len(groups) - SIZE + 1) for groups in documents.values())
        print(f"{label}: {sum(count for _, count in hits)}/{total} windows "
              f"with new five-group repeats after one internal omission: {hits}")
    dorffler_examples()


if __name__ == "__main__":
    main()
