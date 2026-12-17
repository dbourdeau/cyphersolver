"""Replay the numeric Falces table and verify the evidence counts."""
import csv
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATES = ("1678-06-05", "1678-06-12", "1678-06-19", "1678-08-21", "1678-11-27", "1679-02-05")


def need(condition, message):
    if not condition:
        raise ValueError(message)


def table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def read_groups(date):
    lines = {}
    path = ROOT / "texts" / date / "cipher.txt"
    for row in path.read_text(encoding="utf-8").splitlines():
        line, *cells = row.split()
        need(cells and line not in lines, f"Check {date} line {line}")
        lines[line] = cells
    return lines


def load_key():
    rows = table("key.tsv")
    exclusions = {(r["date"], r["line"], int(r["position"]), r["code"])
                  for r in table("excluded.tsv")}
    counts = defaultdict(Counter)
    for i, date in enumerate(DATES[:-1], 1):
        for line, cells in read_groups(date).items():
            for slot, token in enumerate(cells, 1):
                mark = (date, line, slot, token.rstrip("?"))
                if mark in exclusions:
                    exclusions.remove(mark)
                elif not token.startswith("~") and "?" not in token:
                    counts[token][f"T{i}"] += 1
    need(not exclusions, "Missing excluded positions")
    keys = {}
    repeated = {}
    for row in rows:
        code, value = row["code"], row["value"]
        need(code not in keys, f"Duplicate key entry {code}")
        seen = counts[code]
        need(len(seen) == int(row["independent_passages"]), f"Dispatch count for {code}")
        need(sum(seen.values()) == int(row["total_attestations"]), f"Total for {code}")
        by_date = ",".join(f"{k}:{v}" for k, v in seen.items())
        need(by_date == row["dispatches"], f"Per-dispatch counts for {code}")
        keys[code] = {"<NULL>": "∅", "<PUNCT>": "·"}.get(value, value)
        if len(seen) >= 2:
            repeated[code] = keys[code]
    print(f"{sum(k.isdigit() for k in keys)} numeric proposals, "
          f"{sum(k.isdigit() for k in repeated)} found in at least two dispatches")
    return keys, repeated


def decode(groups, key, mask=False):
    result = {}
    for label, terms in groups.items():
        outputs = []
        for raw in terms:
            if raw.startswith("~"):
                outputs.append("×")
            elif raw == "[?]" or (mask and "?" in raw):
                outputs.append("?")
            else:
                outputs.append(key.get(raw.rstrip("?"), "?"))
        result[label] = outputs
    return result


def normalize(text):
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub("[^a-z]", "", plain)


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(new[-1] + 1, row[j] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def report(label, outputs, period):
    cells = [v for line in outputs.values() for v in line if v != "×"]
    assigned = len(cells) - cells.count("?")
    # Unknown signs, nulls and punctuation contribute no letters to this metric.
    pred = normalize("".join(cells))
    ref = normalize(period)
    edits = distance(pred, ref)
    agreement = 1 - edits / max(len(pred), len(ref))
    print(f"{label}  {assigned}/{len(cells)} assigned  "
          f"{edits} edits over max({len(pred)}, {len(ref)})  {agreement:.2%}")


def main():
    key, repeated = load_key()
    for date in DATES:
        folder = ROOT / "texts" / date
        groups = read_groups(date)
        outputs = decode(groups, key)
        rendered = "".join(label + " " + " ".join(v) + "\n" for label, v in outputs.items())
        need(rendered == (folder / "mechanical.txt").read_text(encoding="utf-8"),
             f"Mechanical output mismatch in {date}")
        period = (folder / "period.txt").read_text(encoding="utf-8")
        report(date, outputs, period)
        if date == DATES[-1]:
            report("Repeated dispatches only", decode(groups, repeated), period)
            report("Uncertain groups masked", decode(groups, key, mask=True), period)


if __name__ == "__main__":
    main()
