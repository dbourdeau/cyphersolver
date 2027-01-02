"""Values of key.tsv against the words printed over the same numbers in three sister letters: C. 689 p. 195 (20 July 1813) and
C. 690 p. 109 (31 Aug. 1813) in Cruikshank, Documentary History of the Campaign upon the Niagara Frontier, 1813, II and III;
C. 690 p. 164 (25 Sept. 1813) in Wood, Select British Documents of the Canadian War of 1812, III part 2, p. 814.
Every number of two or more figures that also stands in the letter of 20 May is listed once for the first two letters together
and once for the third (sisters.tsv), with 16 = I. Run: python check_support.py"""
import csv
from pathlib import Path
import replay

k = replay.key()
tally = {"Cruikshank II and III": [0, 0], "Wood III.2": [0, 0]}
for r in csv.DictReader((Path(__file__).parent / "sisters.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t"):
    *ops, num = r["numbers"].split(".")
    got = k[num][replay.OP[ops[-1]] - 1 if ops else 0]
    t = tally["Wood III.2" if r["letter"].endswith("164") else "Cruikshank II and III"]
    t[0] += got == r["printed"]
    t[1] += 1
    if got != r["printed"]:
        print("differs:", r["letter"], r["numbers"], "book:", got, "printed:", r["printed"])
for name, (ok, n) in tally.items():
    print(f"{name}: {ok} of {n} agree")
