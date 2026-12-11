"""Score a key sheet against family E's 29 frozen shape-value pairs (PROTOCOL_v2 test A, amendment 1 point 2).

Input: a TSV made by reading the sheet (columns: shape, letter), one row for each of the 29 shapes; letter is the
letter the sheet gives that shape, or "absent". Agreements, disagreements and a null: the sheet's letters shuffled
10,000 times among the shapes it has (seed 20261210). MATCH = 15+ agree, 3 or fewer disagree, and agreement above
every shuffle; RELATIVE = 8-14 agree (same null reported).
The table is made from the DECODE image and kept locally (DECODE material): no sheet's values are included here.
Usage: python3 -I match_null.py sheet_R5xxx.tsv
"""
import random
import sys

E = {"dvt": "e", "dvb": "a", "o": "a", "T": "a", "oo": "i", "w": "i", "e": "o", "8x": "o", "rc": "n", "pib": "n",
     "B": "s", "bt": "s", "bx": "l", "q+": "l", "m": "r", "p^": "t", "h": "t", "3": "d", "6": "d", "s": "c",
     "pi": "c", "3d": "p", "eq": "p", "9": "u", "8/": "m", "ii": "h", "dd": "f", "C": "f", "z4": "e"}


def main(path):
    sheet = {}
    for ln in open(path, encoding="utf-8"):
        if not ln.strip() or ln.startswith(("#", "shape\t")):
            continue
        shape, letter = ln.rstrip("\n").split("\t")[:2]
        sheet[shape] = letter.strip().lower()
    missing = [s for s in E if s not in sheet]
    if missing:
        raise SystemExit("rows missing for: " + " ".join(missing))
    present = [s for s in E if sheet[s] not in ("absent", "")]
    agree = sum(sheet[s] == E[s] for s in present)
    disagree = len(present) - agree
    rng = random.Random(20261210)
    letters = [sheet[s] for s in present]
    null = []
    for _ in range(10000):
        rng.shuffle(letters)
        null.append(sum(l == E[s] for s, l in zip(present, letters)))
    mx = max(null)
    verdict = ("MATCH" if agree >= 15 and disagree <= 3 and agree > mx else
               "RELATIVE" if 8 <= agree <= 14 else "no match")
    print(f"{path}: shapes on sheet {len(present)} of 29; agree {agree}; disagree {disagree}; "
          f"shuffled mean {sum(null)/len(null):.2f}, max {mx}; share of shuffles >= observed "
          f"{sum(n >= agree for n in null)/len(null):.4f}; {verdict}")
    for s in present:
        if sheet[s] != E[s]:
            print(f"   disagrees: {s} family E {E[s]}, sheet {sheet[s]}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        main(p)
