#!/usr/bin/env python3
"""Replay the two image-53 witnesses and separately compare published extensions."""
import argparse
import csv
import hashlib
import io
import json
import math
import random
import re
from collections import Counter
from itertools import groupby
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
KEY_FILES = (
    ("key.tsv", "c4e208fe3c39689f1dba15fc8635c8d4fc42efd7391280ef6d09d82ae28c8f47", 4),
    ("key_1741.tsv", "865cbb5ed0d0903390ac6a9e995afe1a17658a9a7d9105dfc1dab653036d2d7e", 4),
    ("key_1742.tsv", "8d92ed854dc28ea3a97278bd4caaf21c5334b08a80f3fe616bce2ec68f00c1ab", 4),
    ("kvant_1741sep/r31_2026-12-09/key_hopken_1741_provenance.tsv",
     "efd7eafdf821fe293e04637b10db008ce5e58db28bcf72ca2884523f59184b73", 2),
)
CORPUS = {"sperling1677": (5665, 5666, 5704), "sperling1678": (5517, 5518, 5519)}


def checked(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected SHA-256 for {path}")
    return data.decode("utf-8")


def verify_inputs():
    for line in (HERE / "witnesses.hashes").read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        checked(HERE / name, digest)


def load_key(name, digest, status_index):
    raw = checked(TARGET / name, digest)
    return {
        row[0]: (row[1], row[status_index])
        for row in csv.reader(io.StringIO(raw), delimiter="\t", quoting=csv.QUOTE_NONE)
        if row and re.fullmatch(r"[0-9]{4}", row[0]) and row[1]
    }


def read_rows(file, field):
    with (HERE / file).open() as handle:
        return {
            (row["side"], int(row["line"])): row[field].split()
            for row in csv.DictReader(handle, delimiter="\t")
        }


def compare_witnesses():
    earlier = read_rows("witness_A.tsv", "ink_in_order")
    cold = read_rows("witness_B.tsv", "groups")
    if cold.keys() != earlier.keys() - {("R", 18)}:
        raise ValueError("Witnesses have different line labels")
    cold["R", 18] = []  # The second witness transcribed digits only.
    corrected = {}
    changes = []
    number = 0
    for locus, tokens in earlier.items():
        line = [i for i, token in enumerate(tokens) if token.isdecimal()]
        if len(line) != len(cold[locus]):
            raise ValueError(f"Witnesses have different group counts on {locus}")
        revised = tokens.copy()
        for group, (index, new) in enumerate(zip(line, cold[locus]), 1):
            old = tokens[index]
            number += 1
            if new != old:
                changes.append((*locus, group, number, old, new))
            revised[index] = new
        corrected[locus] = revised
    if number != 405 or changes != [("L", 3, 7, 36, "1034", "1834")]:
        raise ValueError(f"Unexpected witness comparison: {number} groups, changes={changes}")
    return earlier, corrected


def supplement_for(group, base, lita, khan, kvant):
    value, status = base.get(group, ("", "unmatched"))
    later_a, status_a = lita.get(group, ("", ""))
    later_b, status_b = khan.get(group, ("", ""))
    later_c, status_c = kvant.get(group, ("", ""))
    supplement_value, source = value, "base" if value else "unmatched"
    if not value and status_b in {"gloss_1741a", "gloss_1742"}:
        supplement_value, source = later_b, status_b
    elif not value and status_c == "glossed_em":
        supplement_value, source = later_c, status_c
    return (value, status, later_a, status_a, later_b, status_b, later_c, status_c,
            supplement_value, source)


def lookup(rows, tables, outdir, name):
    counts, distinct = Counter(), set()
    confirmed_runs = []
    with (
        (outdir / f"{name}_digits.txt").open("w") as digits,
        (outdir / f"{name}_lookup.txt").open("w") as full,
        (outdir / f"{name}_confirmed.txt").open("w") as firm,
        (outdir / f"{name}_groups.tsv").open("w") as ledger,
    ):
        print("# Four-digit baseline groups, one physical row per line, side and row in comment.", file=digits)
        print("# The mark above L01 and the clear passages remain in the witness tables.", file=digits)
        print("side\tline\tposition\tink\tbase_value\tbase_status\tlita_value\tlita_status"
              "\tkhan_value\tkhan_status\tkvant_value\tkvant_status\tsupplement_value\tsupplement_source",
              file=ledger)
        by_side = {"L": [], "R": []}
        for (side, line), tokens in rows.items():
            num, full_row, firm_row = [], [], []
            for position, token in enumerate(tokens, 1):
                data = ("", "clear_or_mark", "", "", "", "", "", "", "", "")
                if token.isdecimal():
                    num.append(token)
                    distinct.add(token)
                    data = supplement_for(token, *tables)
                    value, status, later_a, _, later_b, _, _, _, alt, source = data
                    counts[status] += 1
                    counts["lita_covered"] += bool(later_a)
                    counts["khan_covered"] += bool(later_b)
                    counts["supplement_covered"] += bool(alt)
                    counts["lita_value_conflicts"] += bool(value and later_a and value != later_a)
                    counts["khan_value_conflicts"] += bool(value and later_b and value != later_b)
                    if source not in {"base", "unmatched"}:
                        counts[source] += 1
                    full_row.append(value or f"⟨{token}⟩")
                    firm_row.append(value if status == "confirmed" else f"⟨{token}⟩")
                else:
                    full_row.append(token)
                    firm_row.append(token)
                    counts["clear_or_mark"] += 1
                by_side[side].append((token, data[1]))
                print(side, f"{line:02}", position, token, *data, sep="\t", file=ledger)
            print(f"# {side}{line:02}", " ".join(num), sep="\n", file=digits)
            print(f"{side}{line:02}", "·".join(full_row), file=full)
            print(f"{side}{line:02}", "·".join(firm_row), file=firm)
        for side, tokens in by_side.items():
            for confirmed, run in groupby(tokens, key=lambda cell: cell[1] == "confirmed"):
                if confirmed:
                    confirmed_runs.append((side, [token for token, _ in run]))
    counts["distinct"] = len(distinct)
    return dict(counts), confirmed_runs


def letters(text):
    return "".join(re.findall(r"[a-zåäö]", text.lower()))


def controls(base, runs, corpus_dir, outpath):
    lines = [
        letters(line)
        for name, numbers in CORPUS.items()
        for number in numbers
        for line in (corpus_dir / name / f"reading_{number}.txt").read_text().splitlines()
        if line.strip() and not line.startswith(("#", "<!--"))
    ]
    triples = Counter(seq[i:i + 3] for seq in lines for i in range(len(seq) - 2))
    histories = Counter()
    for triple, count in triples.items():
        histories[triple[:2]] += count

    def score(mapping):
        total, size = 0.0, 0
        for _, run in runs:
            decoded = letters("".join(mapping[group] for group in run))
            for i in range(len(decoded) - 2):
                triple = decoded[i:i + 3]
                total += math.log((triples[triple] + 0.5) / (histories[triple[:2]] + 0.5 * 29))
                size += 1
        return total / size

    groups = sorted({group for _, run in runs for group in run})
    values = [base[group][0] for group in groups]
    observed = score(dict(zip(groups, values)))
    rng = random.Random(53)
    shuffled = []
    for _ in range(499):
        rng.shuffle(values)
        shuffled.append(score(dict(zip(groups, values))))
    with outpath.open("w") as handle:
        print("trial\tmean_log_probability", file=handle)
        print(f"observed\t{observed:.12f}", file=handle)
        for i, result in enumerate(shuffled, 1):
            print(f"{i}\t{result:.12f}", file=handle)
    return {
        "corpus_letters": sum(map(len, lines)),
        "actual": observed,
        "best_shuffled": max(shuffled),
        "at_least_actual": sum(result >= observed for result in shuffled),
        "runs_8_or_longer": dict(Counter(side for side, run in runs if len(run) >= 8)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--corpus-targets", type=Path, default=TARGET.parent)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    verify_inputs()
    tables = tuple(load_key(*paths) for paths in KEY_FILES)
    earlier, corrected = compare_witnesses()
    report = {"agreement": 404, "groups": 405}
    for name, rows in (("before", earlier), ("corrected", corrected)):
        counts, runs = lookup(rows, tables, args.out, name)
        report[name] = {
            "counts": counts,
            "control": controls(tables[0], runs, args.corpus_targets, args.out / f"{name}_null.tsv"),
        }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
