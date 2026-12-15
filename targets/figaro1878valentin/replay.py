"""Replay the October witness and optionally rebuild its aligned values from Navarro's public list."""

import argparse
import csv
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
LABEL = "5712"
DIVIDED = True
SOURCES = {"key": "decryption.tsv (October occurrences of Navarro Leiva’s published V. T. A. alphabet)",
           "transcription": "transcription.txt", "reading": "reading.txt"}
SIGN_SPANS = re.compile(r"⟦([^⟦⟧]+)⟧")
SOURCE_RULE = re.compile(r"([A-Z](?:,[A-Z])?)=([a-z0-9+]+(?:/[a-z0-9+]+)*)")


def cipher_words():
    """Treat the drop-cap P as p for one reading of the opening."""
    print_groups = SIGN_SPANS.findall((HERE / "transcription.txt").read_text(encoding="utf-8"))
    assert len(print_groups) == 10 and print_groups[0].startswith("P ")
    print_groups[0] = "p" + print_groups[0][2:]
    return [group.replace("-1-", "+") for group in print_groups]


def aligned_values():
    """Align the stored October occurrence values with the physical groups."""
    groups = cipher_words()
    with (HERE / "decryption.tsv").open(encoding="utf-8", newline="") as file:
        records = list(csv.DictReader(file, delimiter="\t"))
    assert [int(row["group"]) for row in records] == list(range(1, 11))
    assert sum(map(len, groups)) == 53 and len(set("".join(groups))) == 22
    pairs = []
    for group, record in zip(groups, records):
        values = record["aligned_values"].split()
        assert len(values) == len(group), f"Occurrence count differs at group {record['group']}"
        pairs.append(list(zip(group, values)))
    return pairs


GROUPS = aligned_values()
EVIDENCE = {sign: value for group in GROUPS for sign, value in group}
assert all(EVIDENCE[sign] == value for group in GROUPS for sign, value in group)
assert {sign for sign, value in EVIDENCE.items() if value == "?"} == {"I"}
POLYPHONY = {sign: value.split("/")[1:] for sign, value in EVIDENCE.items() if "/" in value}


def mechanical():
    """Give the repository adapter the first published value and declared alternatives."""
    return [(f"{LABEL}.{position:02d}", [[(sign, value.split("/")[0] if value != "?" else None)
                                         for sign, value in group]])
            for position, group in enumerate(GROUPS, 1)]


def reading():
    words = (HERE / "reading.txt").read_text(encoding="utf-8").split()
    assert len(words) == len(GROUPS)
    return {f"{LABEL}.{position:02d}": word for position, word in enumerate(words, 1)}


def compare_source(path):
    """Independently rebuild the alignment from a local copy of the credited key source."""
    lines = path.read_text(encoding="utf-8").splitlines()
    entry = next(line for line in lines if line.startswith("18770828-VTAJ "))
    published = {}
    for letters, signs in SOURCE_RULE.findall(entry.rsplit(" - homophonic:", 1)[1]):
        for sign in signs.split("/"):
            published.setdefault(sign, set()).update(letters.split(","))
    for group in GROUPS:
        for sign, value in group:
            actual = "/".join(sorted(published.get(sign, {"?"})))
            assert actual == value, (sign, actual, value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--published-source", type=Path, help="local copy of Navarro's solutions_list.txt")
    options = parser.parse_args()
    if options.published_source:
        compare_source(options.published_source)
    words = [word.rstrip(".") for word in reading().values()]
    assert len(words) == len(GROUPS) == 10
    for position, (group, word) in enumerate(zip(GROUPS, words), 1):
        if word != "[…]":
            assert len(word) == len(group)
            assert all(letter in value.split("/") for letter, (_, value) in zip(word, group))
        spelled = "".join("{" + value + "}" if "/" in value else value for _, value in group)
        print(f"{position}\t{''.join(sign for sign, _ in group)}\t{spelled}\t{word}")
    supported = {position: word for position, word in enumerate(words, 1) if word != "[…]"}
    assert supported == {2: "LUNDY", 3: "MINUIT", 7: "ENOUGH", 9: "ALL", 10: "TIME"}
    print("5 lexical matches in 10 printed cipher groups. Text state: decoded, not read.")


if __name__ == "__main__":
    main()
