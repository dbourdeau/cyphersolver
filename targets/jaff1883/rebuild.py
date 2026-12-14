"""Rebuild two manuscript-specific maps and enumerate uncertain predictions."""
import argparse
from collections import Counter, defaultdict
import csv
import io
import re
from random import Random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "evidence/all-occurrences.tsv"
PAGES = ("77", "79")


def tsv(header, rows):
    out = io.StringIO()
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue()


def clean(text):
    return "?" not in text and "/" not in text


def best_shuffle(key, probes):
    rng = Random(1883)
    labels = list(key.values())
    maxima = []
    for _ in range(1000):
        rng.shuffle(labels)
        permuted = dict(zip(key, labels))
        maxima.append(sum(permuted[code] == gloss for code, gloss in probes))
    return max(maxima)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with SOURCE.open(newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    frozen = []
    for line in (HERE / "evidence/cold-pairs.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        address, text = line.split(" ", 1)
        text = re.sub(r"\{[^}]*\}", "", text)
        for index, token in enumerate(text.split(), 1):
            code, gloss = token.split("=", 1)
            frozen.append({"locus": f"{address}.{index:02}", "code": code, "gloss": gloss})
    assert rows == frozen
    counts = Counter(row["locus"].split(".")[0] for row in rows)
    assert counts == {"77": 67, "79": 52}
    local = {page: defaultdict(list) for page in PAGES}
    for row in rows:
        local[row["locus"].split(".")[0]][row["code"]].append((row["locus"], row["gloss"]))
    assert [len(local[p]) for p in PAGES] == [34, 31]

    values = {}
    files = {}
    for page, groups in local.items():
        values[page] = {}
        output = []
        for code in groups:
            entries = groups[code]
            certain = sorted({gloss for _, gloss in entries if clean(gloss)})
            assert len(certain) <= 1
            value = certain[0] if certain else ""
            if value:
                values[page][code] = value
            firm = [locus for locus, gloss in entries if clean(gloss)]
            equivocal = [f"{locus}={gloss}" for locus, gloss in entries if not clean(gloss)]
            output.append((code, value, len(firm), " ".join(firm), " ".join(equivocal)))
        files[f"p{page}-map.tsv"] = tsv(("code", "clear_value", "clear_count", "clear_loci", "equivocal_loci"),
                                            sorted(output, key=lambda item: int(item[0])))
    assert [len(values[p]) for p in PAGES] == [33, 31]

    merged = []
    for code in sorted(set().union(*local.values()), key=int):
        a, b = [values[p].get(code, "") for p in PAGES]
        if a and b and a != b:
            result, status = "", "cross-wire conflict"
        elif a and b:
            result, status = a, "both wires"
        else:
            result, status = a or b, "p77 only" if a else "p79 only"
        merged.append((code, a, b, result, status))
    assert Counter(row[-1] for row in merged) == {
        "both wires": 21, "p77 only": 11, "p79 only": 9, "cross-wire conflict": 1
    }
    assert [item for item in merged if item[-1] == "cross-wire conflict"] == [
        ("85", "س", "ر", "", "cross-wire conflict")
    ]
    files["combined-map.tsv"] = tsv(("code", "p77", "p79", "candidate", "support"), merged)

    uncertain = []
    for row in rows:
        page, code, gloss = row["locus"].split(".")[0], row["code"], row["gloss"]
        if clean(gloss):
            continue
        own = values[page].get(code, "")
        other = values[next(p for p in PAGES if p != page)].get(code, "")
        if own and other:
            assert own == other
        uncertain.append((row["locus"], code, gloss, own, other, own or other, "unscored on image"))
    assert len(uncertain) == 5
    files["unscored-predictions.tsv"] = tsv(
        ("locus", "code", "ink_record", "same_wire", "other_wire", "proposed", "image_result"), uncertain
    )

    transfer = []
    for source_page, test_page in (("79", "77"), ("77", "79")):
        scores = Counter()
        for row in rows:
            if row["locus"].split(".")[0] != test_page:
                continue
            value = values[source_page].get(row["code"], "")
            if not clean(row["gloss"]):
                scores["uncertain"] += 1
            elif not value:
                scores["unmapped"] += 1
            else:
                scores["match" if value == row["gloss"] else "conflict"] += 1
        transfer.append((source_page, test_page, scores["match"], scores["conflict"],
                         scores["unmapped"], scores["uncertain"]))
    assert transfer == [("79", "77", 48, 1, 13, 5), ("77", "79", 40, 1, 11, 0)]
    files["transfer-summary.tsv"] = tsv(
        ("trained_page", "compared_page", "matches", "conflicts", "unmapped_clear", "uncertain"), transfer
    )

    # Preserve the initial insertion order for the archived shuffles.
    key = values["79"]
    probes = [(r["code"], r["gloss"]) for r in rows if r["locus"].startswith("77.")
              and clean(r["gloss"]) and r["code"] in key]
    assert best_shuffle(key, probes) == 17
    print("Expanded comparison: best of 1,000 seed-1883 label shuffles = 17.")

    def sample(name):
        with (HERE / "evidence" / name).open(newline="") as stream:
            return list(csv.DictReader(stream, delimiter="\t"))

    pilot_key = {r["code"]: r["value"] for r in sample("p79-key.tsv")}
    pilot = [(r["code"], r["value"]) for r in sample("p77-probes.tsv") if r["image_status"] == "clear"]
    assert len(pilot) == sum(pilot_key[code] == gloss for code, gloss in pilot) == 15
    assert best_shuffle(pilot_key, pilot) == 5
    print("Earlier pilot: 15/15 clear positions, best of 1,000 seed-1883 label shuffles = 5.")

    for name, data in files.items():
        path = HERE / name
        if args.check:
            assert path.read_text() == data, name
        else:
            path.write_text(data)
    print("p77: 33 clear mappings out of 34 observed codes; p79: 31 clear mappings.")
    print("Combined: 42 labels, 41 candidate assignments, 21 shared, 85 conflicted.")
    print(transfer)


if __name__ == "__main__":
    main()
