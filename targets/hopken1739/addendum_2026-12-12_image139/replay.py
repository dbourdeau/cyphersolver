"""Reproduce the image 139 collation, fixed-key substitutions, and exact-word count."""

from collections import Counter
import argparse
import csv
from io import StringIO
from pathlib import Path


HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
FRENCH = TARGET / "addendum_2026-12-02/key_corrected.tsv"
SWEDISH = TARGET / "prabal_addendum/key_swedish.tsv"
PUBLISHED_FRENCH_FIXES = {"1462", "1143", "1021", "1601", "1624", "1529", "1173"}
PUBLISHED_CONFLICTS = {"1220", "1352", "1742"}
# Prabal's later collation, prabal_addendum/check.md, preserves the original table as filed.
PUBLISHED_SWEDISH_FIXES = {"1457": "ba", "1608": "ar", "1675": "Am"}


def read_tsv(path):
    with path.open(encoding="utf-8") as source:
        return list(csv.DictReader((row for row in source if not row.startswith("#")), delimiter="\t"))


def load_keys():
    french = {
        row["group"]: (row["value"], row["status"])
        for row in read_tsv(FRENCH)
        if row["value"] and not row["status"].startswith("unresolved")
    }
    swedish = {row["group"]: row for row in read_tsv(SWEDISH)}
    return french, swedish


def lookup(group, french, swedish, reviewed=True):
    fr = french.get(group)
    sv = swedish.get(group)
    if reviewed and group in PUBLISHED_SWEDISH_FIXES:
        return PUBLISHED_SWEDISH_FIXES[group], "published Swedish correction", True
    if fr and group in PUBLISHED_FRENCH_FIXES:
        return fr[0], "published French correction", True
    if fr and group in PUBLISHED_CONFLICTS:
        return fr[0], "published reconciliation", True
    if sv and sv["tier"] == "swedish_gloss":
        return sv["value"], sv["grade"], True
    if fr and fr[1] == "confirmed":
        return fr[0], "French confirmed", True
    if sv and sv["tier"] == "bare_inferred":
        return sv["value"], "published bare inferred", False
    if fr:
        return fr[0], f"French {fr[1]}", False
    return "", "unmapped", False


def original_counts(pair, sol, keys):
    french, swedish = keys
    table = french.copy()
    pair_cipher = [g for line in pair for g in line]
    pair_base = Counter(table.get(group, ("", "unmatched"))[1] for group in pair_cipher)
    for group, row in swedish.items():
        if row["tier"] != "swedish_gloss" or not row["grade"].startswith("glossed_"):
            continue
        value, status = table.get(group, ("", "unmatched"))
        if status == "confirmed" and value != row["value"]:
            table[group] = (value, "confirmed_conflict")
        else:
            table[group] = (row["value"], "swedish_gloss")
    pair_combined = Counter(table.get(group, ("", "unmatched"))[1] for group in pair_cipher)
    sol_baseline = Counter(
        "direct" if direct else "weaker" if value else "unmapped"
        for line in sol for group in line
        for value, _, direct in [lookup(group, *keys, reviewed=False)]
    )
    return {
        "pair corrected base": pair_base,
        "pair Swedish lookup": pair_combined,
        "Sol blind Swedish lookup": sol_baseline,
    }


def collate():
    original_pair = read_tsv(HERE / "pair.rows.tsv")
    pair = [[g for g in row["ink_in_order"].split() if g.isdecimal()] for row in original_pair]
    sol = [line.split() for line in (HERE / "sol.rows.txt").read_text().splitlines()]
    assert len(pair) == len(sol) == 11
    assert [len(row) for row in pair] == [len(row) for row in sol]
    rows = [row.copy() for row in sol]
    disagreements = read_tsv(HERE / "disagreements.tsv")
    digit_rows = {
        (int(row["line"]), int(row["after_or_at_group"])): row
        for row in disagreements if row["kind"] == "digit"
    }
    actual = set()
    for i, (a, b) in enumerate(zip(pair, sol), 1):
        for j, (first, second) in enumerate(zip(a, b), 1):
            if first != second:
                decision = digit_rows[i, j]
                assert (first, second) == (decision["pair_blind"], decision["Sol_blind"])
                rows[i - 1][j - 1] = decision["replay_value"]
                actual.add((i, j))
    assert actual == set(digit_rows)
    return pair, sol, rows, digit_rows


def project(rows, decisions, keys):
    marks = {(int(r["line"]), int(r["after_group"])): r
             for r in read_tsv(HERE / "collated.ink.tsv")}
    spans = []
    lines = []
    for i, row in enumerate(rows, 1):
        pieces = []
        for j, group in enumerate(row, 1):
            value, rank, direct = lookup(group, *keys)
            mark = marks.get((i, j), {})
            reading = value if direct else f"⟨{group}⟩"
            if mark.get("type") == "raised ring":
                reading += "°"
            if mark.get("type") in {"clear", "punctuation"}:
                reading += f" «{mark['ink']}»"
            pieces.append(reading)
            decision = decisions.get((i, j), {})
            alternative = ""
            if decision.get("disposition") == "disputed":
                alternative = decision["pair_blind"]
            spans.append({
                "index": len(spans) + 1, "line": i, "group": j, "ink": group,
                "alternative": alternative, "value": value, "grade": rank,
                "direct": int(direct), "mark": mark.get("ink", ""),
            })
        lines.append(" ".join(pieces))
    return spans, lines


def count_words(spans):
    words = read_tsv(HERE / "words.tsv")
    last = exact = 0
    for word in words:
        start, end = int(word["start"]), int(word["end"])
        assert last + 1 == start <= end
        if word["class"] == "exact":
            values = []
            for member in spans[start - 1:end]:
                assert member["direct"] and not member["alternative"]
                value = member["value"].strip("[]")
                if member["mark"] == "°":
                    assert value.count("a") == 1
                    value = value.replace("a", "å")
                values.append(value)
            assert "".join(values) == word["reading"], (word, values)
            exact += 1
        last = end
    assert last == len(spans)
    return exact, len(words)


def emit(name, content, write):
    path = HERE / name
    data = content.encode("utf-8")
    if write:
        path.write_bytes(data)
    else:
        assert path.read_bytes() == data, f"replay differs: {name}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the four derived text artifacts")
    args = parser.parse_args()
    pair, sol, rows, decisions = collate()
    keys = load_keys()
    spans, lines = project(rows, decisions, keys)
    exact, words = count_words(spans)
    joined = [g for row in rows for g in row]
    ledger = StringIO()
    writer = csv.DictWriter(ledger, list(spans[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(spans)
    variants = []
    for br in ("1098", "1998"):
        for army in ("1606", "1608"):
            numbers = joined.copy()
            numbers[45], numbers[52] = br, army
            hits = sum(lookup(group, *keys)[2] for group in numbers)
            variants.append(f"{br}\t{army}\t{hits}")
    figures = [
        f"{len(joined)} groups, {len(set(joined))} distinct, {len(rows)} manuscript lines",
        f"{sum(s['direct'] for s in spans)} direct with preferred digits, "
        f"{sum(s['direct'] and not s['alternative'] for s in spans)} direct independent of the disputed digits",
        f"{exact}/{words} exact cipher words; {words-exact} holes",
    ]
    for name, counts in original_counts(pair, sol, keys).items():
        figures.append(f"{name}: {dict(sorted(counts.items()))}")
    figures.extend(["", "line 5 group 5\tline 6 group 2\tdirect groups", *variants])
    emit("transcription.txt", "\n".join(" ".join(row) for row in rows) + "\n", args.write)
    emit("decryption.txt", "\n".join(lines) + "\n", args.write)
    emit("lookup.tsv", ledger.getvalue(), args.write)
    emit("counts.txt", "\n".join(figures) + "\n", args.write)
    print("\n".join(figures))


if __name__ == "__main__":
    main()
