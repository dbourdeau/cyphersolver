"""Decode the three code groups of Bowdoin to Jefferson, 22 Aug 1806, with the historical 1385 table, and count how
often a shuffled table gives the same kind of result.

Table: targets/morris1813/beling/key/codebook_M97_13_transcription.csv (column `reading`), the State Department
code in which 1385 = the (Weber, WE028), as transcribed from its key sheets (NARA M97 roll 13 frames 1056-1057).

Rule (set before the decode was run): the table fits if 890 reads "lord" and group B (184.890.1096) reads "his" +
"lord" + anything. Null: 1,000 tables made by permuting the 1,600 readings among the codes (seed 18060822).

  python research/bowdoin_jefferson_1806_08_22/check.py
"""
import csv, pathlib, random

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TABLE = ROOT / 'targets/morris1813/beling/key/codebook_M97_13_transcription.csv'
GROUPS = {'A': [890, 1453, 451, 804, 501], 'B': [184, 890, 1096], 'C': [890, 654, 713, 157, 1382]}


def load():
    with open(TABLE, newline='', encoding='utf-8') as f:
        return {int(r['code_number']): r['reading'] for r in csv.DictReader(f)}


def fits(key):
    return key[890].lower() == 'lord' and key[184].lower() == 'his'


def main():
    key = load()
    for g, nums in GROUPS.items():
        print(g, '.'.join(map(str, nums)), '=', ' | '.join(key[n] for n in nums))
    print('rule met by the table:', fits(key))
    codes = sorted(key)
    vals = [key[c] for c in codes]
    rng = random.Random(18060822)
    hits = 0
    for _ in range(1000):
        rng.shuffle(vals)
        hits += fits(dict(zip(codes, vals)))
    print('shuffled tables meeting the rule: %d of 1000' % hits)


if __name__ == '__main__':
    main()
