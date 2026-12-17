"""Reproduce the numeric readings and check counts without folding digits away."""

import csv
import io
import sys
from collections import Counter

from solve import HERE, decode, source, table


def replay(write=False):
    key = {r["sign"]: int(r["digit"]) for r in table("key.tsv")}
    rows = source()
    witness = {r["line"][3:]: r["signs"].split() for r in table("second_pass.tsv")}
    assert set(witness) == {n for n in rows if n[2:].isdigit()}
    compare = Counter()
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter="\t", lineterminator="\n")
    writer.writerow(["line", "signs", "literal", "places"])
    for name, row in rows.items():
        assert all("?" in s or s in key for s in row)
        if name in witness:
            assert len(row) == len(witness[name]) == 7
            for a, b in zip(row, witness[name]):
                if "?" in a + b:
                    compare["uncertain"] += 1
                elif a == b:
                    compare["same"] += 1
                else:
                    print("Variant:", name, a, b)
                    assert key[a] == key[b]
                    compare["same digit only"] += 1
        literal = " ".join(str(key[s]) if s in key else "[" + s + "]" for s in row)
        writer.writerow(["n1." + name, " ".join(row), literal, decode(row, key)])
    file = HERE / "reading.tsv"
    if write:
        file.write_text(buf.getvalue(), encoding="utf-8")
    assert file.read_text(encoding="utf-8") == buf.getvalue(), "reading.tsv differs"
    print("Second pass:", dict(compare))
    # Count from the replayed file, including every uncertain position.
    lines = list(table("reading.tsv"))
    for tag in ("S", "M", "T", "all"):
        vals = [
            r["places"] for r in lines if tag == "all" or r["line"].split(".")[1] == tag
        ]
        all_digits = "".join(vals)
        total = len(all_digits)
        certain = total - all_digits.count("?")
        full = [v for v in vals if "?" not in v]
        print(
            tag,
            f"{certain}/{total} digits ({100 * certain / total:.2f}%),",
            f"{len(full)}/{len(vals)} whole numbers, {len(''.join(full))} places in them",
        )
    counts = Counter(g for row in rows.values() for g in row if g in key)
    print("Sign counts:", counts.most_common())
    print(
        "Repeated strings:",
        [(s, n) for s, n in Counter(r["signs"] for r in lines).items() if n > 1],
    )


if __name__ == "__main__":
    replay("--write" in sys.argv)
