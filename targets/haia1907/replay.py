"""Replay the Hague wires, audit measured reading and reproduce the controls."""

import csv
from itertools import permutations
from pathlib import Path
from string import ascii_uppercase
import sys
from unicodedata import normalize

HERE = Path(__file__).resolve().parent
FIRST = HERE / "evidence" / "initial"
COLD = HERE / "evidence" / "cold"
KEY = (HERE / "key.txt").read_text(encoding="utf-8").strip()
ABC = ascii_uppercase
DIVIDED = True
SOURCES = {
    "key": "key.txt",
    "transcription": "no2-cipher.txt, no3-cipher.txt, no5-cipher.txt",
    "reading": "no2-reading.md, no3-reading.md, no5-reading.md",
}


def letters(stream):
    return "".join(sign for sign in normalize("NFD", stream.upper()) if sign in ABC)


def numbered(path):
    return [line.split("\t", maxsplit=1)
            for line in path.read_text(encoding="utf-8").splitlines()]


def cold_runs(name, column):
    with (COLD / name).open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    assert [row["run"] for row in rows] == list("123456")
    return [(label, row[column]) for label, row in zip("abcdef", rows)]


def complete_wire():
    by_section = {}
    with (HERE / "evidence/no3-complete/GROUPS.tsv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["kind"] == "cipher":
                assert decode(row["printed"]) == row["literal"]
                by_section.setdefault(row["section"].zfill(2), []).append(row["printed"])
    full = [(k, " ".join(v)) for k, v in by_section.items()]
    prefix = numbered(FIRST / "no3-cipher.tsv")
    assert [g for _, line in full for g in line.split()][:45] == [g for _, line in prefix for g in line.split()]
    return full


def wires():
    return {
        # Image re-reading of four glyphs, 15 Dec 2026; the frozen training file is kept unchanged.
        "no2": numbered(HERE / "evidence/writeup/no2-cipher.tsv"),
        "no3": complete_wire(),
        "no5": cold_runs("cold-run-transcription.tsv", "cipher"),
    }


def group_units(group, key):
    pairs = []
    for position, cipher in enumerate(group):
        phase = position % len(key)
        plain = None if cipher == "?" else ABC[(ABC.index(cipher) - ABC.index(key[phase])) % 26]
        pairs.append((f"{cipher}/{phase + 1}", plain))
    return pairs


def decode(group, key=KEY):
    return "".join(value or "?" for _, value in group_units(group, key))


def grouped(rows):
    by_run = {}
    for run, line in rows:
        by_run.setdefault(run, []).extend(line.split())
    return by_run


def mechanical():
    for doc, rows in wires().items():
        for run, groups in grouped(rows).items():
            yield f"{doc}/{run}", [group_units(group, KEY) for group in groups]


def reading():
    sections = {}
    for doc, rows in wires().items():
        paragraphs = (HERE / f"{doc}-reading.md").read_text(encoding="utf-8").strip().split("\n\n")
        runs = grouped(rows)
        assert len(paragraphs) == len(runs), doc
        for run, body in zip(runs, paragraphs):
            sections[f"{doc}/{run}"] = body
    return sections


def distance(left, right):
    previous = list(range(len(right) + 1))
    for i, lchar in enumerate(left, start=1):
        current = [i]
        for j, rchar in enumerate(right, start=1):
            current.append(min(previous[j] + 1, current[-1] + 1,
                               previous[j - 1] + (lchar != rchar)))
        previous = current
    return previous[-1]


def measure(cipher, reference, key):
    comparisons = [("".join(decode(group, key) for group in groups), letters(reference[run]))
                   for run, groups in cipher.items()]
    edits = sum(distance(left, right) for left, right in comparisons)
    length = sum(max(len(left), len(right)) for left, right in comparisons)
    return edits, length, 1 - edits / length


def tests():
    first = wires()
    c3 = grouped(numbered(FIRST / "no3-cipher.tsv"))
    r3 = dict(numbered(FIRST / "no3-author-reference.tsv"))
    c5 = grouped(first["no5"])
    r5 = dict(cold_runs("funag-p37-reference.tsv", "reference"))
    old_c5 = grouped(numbered(FIRST / "no5-cipher.tsv"))
    old_r5 = dict(numbered(FIRST / "no5-author-reference.tsv"))
    assert c5["f"].count("XPFSRCTG") == 1
    assert letters(r5["f"]).count("PARAQUES") == 1
    masked_c5 = c5 | {"f": [group for group in c5["f"] if group != "XPFSRCTG"]}
    masked_r5 = r5 | {"f": letters(r5["f"]).replace("PARAQUES", "")}
    alternate = c5 | {"a": ["ZTQ" if group == "ZIQ" else group for group in c5["a"]]}
    return (
        ("No. 3 frozen first sheet", c3, r3),
        ("No. 3 corrected sheet boundary", c3, r3 | {"03": r3["03"].removesuffix(" EXCETUANDO")}),
        ("No. 5 frozen initial comparison", old_c5, old_r5),
        ("No. 5 earlier cipher, literal reference", old_c5, r5),
        ("No. 5 cold cipher, earlier reference", c5, old_r5),
        ("No. 5 cold cipher, literal reference", c5, r5),
        ("No. 5 postmark alternate, literal reference", alternate, r5),
        ("No. 5 cold cipher, shared crib group masked", masked_c5, masked_r5),
    )


def score_table():
    orders = ["".join(order) for order in permutations(KEY) if "".join(order) != KEY]
    rows = ["comparison\tedits\tdenominator\tsimilarity\tbest_other_permutation\tpass"]
    for label, cipher, reference in tests():
        edits, length, score = measure(cipher, reference, KEY)
        control = max(measure(cipher, reference, key)[2] for key in orders)
        passed = score >= 0.80 and score > control
        rows.append(f"{label}\t{edits}\t{length}\t{score:.6f}\t{control:.6f}\t{str(passed).lower()}")
        assert passed, label
    return "\n".join(rows) + "\n"


def count_table(all_wires):
    with (HERE / "group-doubts.tsv").open(encoding="utf-8", newline="") as file:
        doubts = {(row["document"], row["run"], int(row["group"]))
                  for row in csv.DictReader(file, delimiter="\t")}
    counted = set()
    rows = ["document\tgroups\tletters\tdistinct\tmarked_groups\texact_group_share"]
    for doc, rows_in in all_wires.items():
        groups = grouped(rows_in)
        positions = {(doc, run, i) for run, gs in groups.items() for i in range(1, len(gs) + 1)}
        counted |= positions
        complete = "".join(group for gs in groups.values() for group in gs)
        n, holes = len(positions), len(doubts & positions)
        rows.append(f"{doc}\t{n}\t{len(complete)}\t{len(set(complete) - {chr(63)})}\t{holes}\t{(n-holes)/n:.6f}")
    assert doubts <= counted
    return "\n".join(rows) + "\n"


def outputs():
    all_wires = wires()
    artifacts = {}
    for doc, rows in all_wires.items():
        artifacts[f"{doc}-cipher.txt"] = "\n".join(line for _, line in rows) + "\n"
        artifacts[f"{doc}-decryption.txt"] = "\n".join(
            " ".join(decode(group) for group in line.split()) for _, line in rows) + "\n"
    artifacts["SCORES.tsv"] = score_table()
    artifacts["COUNTS.tsv"] = count_table(all_wires)
    return artifacts


def main():
    # Two of the seven-character training groups extend the recovered period.
    clear_pairs = (("UTFSEWH", "MERADOS"), ("XPFSRCT", "PARAQUE"), ("VDGHPAH", "NOSPOSS"))
    assert all(decode(cipher) == plain for cipher, plain in clear_pairs)
    assert {label for label, _ in mechanical()} == set(reading())
    overwrite = sys.argv[1:] == ["--write"]
    if not overwrite and sys.argv[1:] not in ([], ["--check"]):
        sys.exit("usage: python3 -I replay.py [--check | --write]")
    for filename, text in outputs().items():
        destination = HERE / filename
        if overwrite:
            destination.write_bytes(text.encode("utf-8"))
        elif destination.read_bytes() != text.encode("utf-8"):
            sys.exit(f"{filename} differs from the replay")
    print("Verified 3 training pairs, 3 wires, 8 score comparisons and group counts.")


if __name__ == "__main__":
    main()
