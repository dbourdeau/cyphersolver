"""Apply the BANDIT table and the additive to transcription.tsv, group by group.

    python targets/bandit1920/decode.py            # print the decryption and the counts
    python targets/bandit1920/decode.py --write    # also write decryption.txt

Plain pair = (cipher pair - additive pair) mod 100, the additive alternating 164320 / 023461 from the first group.
A pair that is not in the table is printed as [nn]; a pair with an unreadable digit as ?.
Nothing is corrected: the output is the key applied to the transcription as it stands.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load():
    with (HERE / "key.tsv").open(encoding="utf-8") as f:
        table = {int(r["cipher"]): r["plain"] for r in csv.DictReader(f, delimiter="\t")}
    with (HERE / "additive.tsv").open(encoding="utf-8") as f:
        add = [r["digits"] for r in csv.DictReader(f, delimiter="\t")]
    with (HERE / "transcription.tsv").open(encoding="utf-8") as f:
        groups = [r["group"] for r in csv.DictReader(f, delimiter="\t")]
    return table, add, groups


def decode(groups, table, add):
    out, pairs, readable, in_table = [], 0, 0, 0
    for i, g in enumerate(groups):
        key = add[i % 2]
        s = ""
        for j in range(3):
            pair, k = g[2 * j:2 * j + 2], int(key[2 * j:2 * j + 2])
            pairs += 1
            if "?" in pair:
                s += "?"
                continue
            readable += 1
            v = (int(pair) - k) % 100
            if v in table:
                s += table[v]
                in_table += 1
            else:
                s += "[%02d]" % v
        out.append(s)
    return out, pairs, readable, in_table


def main():
    table, add, groups = load()
    out, pairs, readable, in_table = decode(groups, table, add)
    lines = ["%d\t%s\t%s" % (n, g, s) for n, (g, s) in enumerate(zip(groups, out), 1)]
    text = "".join(out).upper()
    summary = "groups %d, pair slots %d, readable %d, in the table %d" % (len(groups), pairs, readable, in_table)
    body = "\n".join(lines) + "\n\nMechanical text (no corrections):\n" + text + "\n\n" + summary + "\n"
    if "--write" in sys.argv:
        (HERE / "decryption.txt").write_text(body, encoding="utf-8", newline="\n")
    print(body)


if __name__ == "__main__":
    main()
