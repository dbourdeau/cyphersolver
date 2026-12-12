"""Audit all 189 positions against the view 40 slip. Run with --show for the ledger."""
import argparse
import csv
import re
import unicodedata
from pathlib import Path

from compare_line2 import read_rows

HERE = Path(__file__).resolve().parent

# One token per sign, including uncertain allocations. A dash has no slip text.
# Keep the slip's spelling here. Group missing letters at the nearest sign
# for the text check only. The comparison uses the explicit exceptions below.
SLIP = """
c h o s e que je l e u r a y bien a ss e u r e n e s t r e poinct et que j a m
a i s i l n y e n t r e r a e n c o r e s quil e n s o i t f o r t
r e ch e r c h e s i l a roynedangleterre & l e s p r o t e s t a n s n e l u y
e n d o nn e n t o cc a s i o n par l e s e c o u r s que l o ndict quil z v e
u ll e n t d o nn e r a c e u - x d e l a r e l i g i o n pour l
e s m a i n t e n i r c o n t r e l e s e d i c tz du roy - - -
"""
# These are differences in spelling between the cipher and slip, not
# extra letters claimed for an individual sign.
SPELLING = {"1.20": "ee", "1.30": "i", "3.3": "c", "5.15": "l", "6.25": "t"}
# Shape comparisons in NOTES.md. Retain Dudout's local values otherwise.
REVISED = {
    "2.22": "quil", "4.30": "quil",
    "1.18": "u", "1.30": "i", "1.31": "a", "2.5": "l", "2.29": "f", "2.30": "o",
    "3.12": "a", "3.15": "l", "3.30": "l", "4.27": "l", "5.15": "l",
    "5.16": "x", "5.23": "l", "5.27": "o", "6.19": "e",
}
# Even a literal November match is insufficient for the disputed m.
OPEN = {"6.3"}


def normalize(text):
    return re.sub("[^a-z&]", "", unicodedata.normalize("NFD", text.lower()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()
    signs = read_rows("ciphertext.tsv", "labels")
    prior = read_rows("november_values.tsv", "values")
    source = (HERE / "slip_fr.txt").read_text(encoding="utf-8")
    start = source.rindex("Chose")
    slip = source[start:source.index("du Roy.", start) + len("du Roy.")]
    assert normalize(SLIP) == normalize(slip)
    lines = SLIP.strip().splitlines()
    assert set(signs) == set(prior) == set(range(1, len(lines) + 1))
    with (HERE / "sign-review.tsv").open(encoding="utf-8") as source:
        review = {r["line"] + "." + r["position"]: r["proposed_value"]
                  for r in csv.DictReader(source, delimiter="\t")}
    for ref in REVISED.keys() & review.keys():
        assert review[ref] == REVISED[ref], ref
    total = 0
    for line, text in enumerate(lines, 1):
        missing = []
        for i, (label, old, token) in enumerate(zip(signs[line], prior[line], text.split(), strict=True), 1):
            ref = f"{line}.{i}"
            value = REVISED.get(ref, old)
            supported = ref not in OPEN and value == SPELLING.get(ref, token)
            if not supported:
                missing.append(i)
            if args.show:
                print(ref, label, old, value, token, "count" if supported else "open", sep="\t")
        count = len(signs[line]) - len(missing)
        print(line, f"{count}/{len(signs[line])}", "open", missing)
        total += count
    size = sum(map(len, signs.values()))
    print(f"{total}/{size} = {total/size:.6f}", size - total, "open")


if __name__ == "__main__":
    main()
