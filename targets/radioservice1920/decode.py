"""Apply the ZVEZDA and ZURNAL tables and the additive 245013 / 310542 to the group lists.

    python targets/radioservice1920/decode.py            # print the decryptions and the counts
    python targets/radioservice1920/decode.py --write    # also write decryption_zvezda49.txt, decryption_zurnal2.txt

Plain pair = (cipher pair - additive pair) mod 100; the additive alternates by group (245013 on odd groups, 310542 on
even groups of the key's own count). Zvezda no. 49: from the first group, no shift. Zurnal no. 2: from group 16 the two
halves of the additive are interchanged (a group counted i from 0 uses the half of group i + 1 once i is 15 or more). On p. 54 of Zurnal a group is missing
(row 30); the key count runs over it, so p. 54 is decoded by row number. A pair outside the table is printed [nn].
Nothing is corrected: the output is the key applied to the transcription as it stands.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def tsv(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def table(name):
    return {int(r["cipher"]): r["plain"] for r in tsv(name)}


def decode(groups, tab, add, swap_after=None):
    out, pairs, in_table = [], 0, 0
    for i, g in enumerate(groups):
        if g == "-":
            out.append("-")
            continue
        par = i if swap_after is None or i < swap_after else i + 1
        key = add[par % 2]
        s = ""
        for j in range(3):
            v = (int(g[2 * j:2 * j + 2]) - int(key[2 * j:2 * j + 2])) % 100
            pairs += 1
            if v in tab:
                s += tab[v]
                in_table += 1
            else:
                s += "[%02d]" % v
        out.append(s)
    return out, pairs, in_table


def report(label, groups, tab, add, swap_after=None):
    out, pairs, ok = decode(groups, tab, add, swap_after)
    return out, "%s: %d groups, %d pairs, %d in the table" % (label, len([g for g in groups if g != "-"]), pairs, ok)


def main():
    add = [r["digits"] for r in tsv("additive.tsv")]
    kz, kj = table("key_zvezda.tsv"), table("key_zurnal.tsv")
    zv = tsv("zvezda49_groups.tsv")
    zu = tsv("zurnal2_groups.tsv")
    blocks = []
    zvezda = {}
    for col in ("merged", "p74", "p85"):
        out, line = report("Zvezda no. 49, " + col, [r[col] for r in zv], kz, add)
        zvezda[col] = out
        blocks.append(line)
    zurnal = {}
    for col, label in (("p51", "Zurnal no. 2, p. 51, key halves swapped after group 15"),
                       ("p54", "Zurnal no. 2, p. 54, key halves swapped after group 15")):
        out, line = report(label, [r[col] for r in zu], kj, add, swap_after=15)
        zurnal[col] = out
        blocks.append(line)
    out, line = report("Zurnal no. 2, p. 51, no swap (control)", [r["p51"] for r in zu], kj, add)
    blocks.append(line)

    zt = ["n\tmerged\tdecoded"] + ["%s\t%s\t%s" % (r["n"], r["merged"], s) for r, s in zip(zv, zvezda["merged"])]
    zt += ["", "Mechanical text, merged column (no corrections):", "".join(zvezda["merged"]).upper(), ""]
    zt += ["Copy p. 74 (typed), decoded:", " ".join(zvezda["p74"]), "Copy p. 85 (handwritten, read at intake; 5/3 and 7/1 uncertain), decoded:",
           " ".join(zvezda["p85"]), ""]
    ut = ["n\tp51\tdecoded"] + ["%s\t%s\t%s" % (r["n"], r["p51"], s) for r, s in zip(zu, zurnal["p51"])]
    ut += ["", "Mechanical text, p. 51 (no corrections):", "".join(zurnal["p51"]).upper(), "",
           "Copy p. 54, decoded by row number:", " ".join(zurnal["p54"]), ""]
    summary = "\n".join(blocks) + "\n"
    if "--write" in sys.argv:
        (HERE / "decryption_zvezda49.txt").write_text("\n".join(zt) + "\n" + summary, encoding="utf-8", newline="\n")
        (HERE / "decryption_zurnal2.txt").write_text("\n".join(ut) + "\n" + summary, encoding="utf-8", newline="\n")
    print("\n".join(zt))
    print("\n".join(ut))
    print(summary)


if __name__ == "__main__":
    main()
