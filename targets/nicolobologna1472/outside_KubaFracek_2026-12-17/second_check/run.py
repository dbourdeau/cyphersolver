"""Compare our sign lists of R5528, R5579 and R5488 with an independent transcription.

prabal-rje transcribed the same DECODE images earlier, with his own labels (two
letters per sign shape, one label set per page). Those files are his work and are
not stored here; point --theirs at a folder holding his
``<record>_p<page>_signs.txt`` files.

The two label sets are aligned row by row. A pair of labels (his, ours) that
recurs at least three times is taken as the same sign under two names. What is
left is printed: places where one of us split a shape the other merged, places
where one sign stands against another, and signs only one of us wrote. Each of
those places in R5528 was then looked at on the image; the verdicts are in
adjudication_r5528.tsv.
"""
import argparse
import collections
import difflib
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent

PAGES = {
    "R5528_p1": (EXP / "exp23_sforza_r5528", None),
    "R5579_p1": (EXP / "exp24_sforza_r5579", "1."),
    "R5579_p2": (EXP / "exp24_sforza_r5579", "2."),
    "R5488_p1": (EXP / "exp25_sforza_r5488", None),
}


def our_values(folder):
    """Our label -> value, from the EXP23 key and the letter's own additions."""
    values = {}
    for path in (EXP / "exp23_sforza_r5528/key.tsv", folder / "key_extra.tsv"):
        if path.exists():
            for line in path.read_text(encoding="utf8").splitlines()[1:]:
                code, value, _, kind = line.split("\t")
                values[code] = value.lower() if kind in ("letter", "word") else "-"
    return values


def his_values(path):
    """His label -> value, from his table of the page; nulls and unknowns as '-' and '?'."""
    values = {}
    if path.exists():
        for line in path.read_text(encoding="utf8").splitlines()[1:]:
            label, _, value = line.split("\t")[:3]
            values[label] = {"null": "-", "none": "?"}.get(value, value.lower())
    return values


def read_rows(path, prefix=None, comment="#"):
    rows = []
    for line in Path(path).read_text(encoding="utf8").splitlines():
        if not line.strip() or line.startswith(comment):
            continue
        n, *signs = line.split()
        if prefix is None or n.startswith(prefix):
            rows.append((n, signs))
    return rows


def align(theirs, ours, rounds=5, recurring=3):
    """Return the flat sign lists, the label pairs and the final alignment."""
    T = [(n, s) for n, r in theirs for s in r]
    O = [(n, s) for n, r in ours for s in r]
    pairs = collections.Counter()
    for (_, a), (_, b) in zip(theirs, ours):
        pairs.update(zip(a, b))
    for _ in range(rounds):
        best = {}
        for (a, b), c in pairs.most_common():
            best.setdefault(a, b)
        sm = difflib.SequenceMatcher(None, [best.get(s, "#" + s) for _, s in T],
                                     [s for _, s in O], autojunk=False)
        pairs = collections.Counter()
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag in ("equal", "replace") and i2 - i1 == j2 - j1:
                pairs.update((T[i1 + k][1], O[j1 + k][1]) for k in range(i2 - i1))
    same = {p for p, c in pairs.items() if c >= recurring}
    # a label used once by each of us, always against the same label, is one sign too
    their_use = collections.Counter(a for a, _ in pairs.elements())
    our_use = collections.Counter(b for _, b in pairs.elements())
    for (a, b), c in pairs.items():
        if c == their_use[a] == our_use[b]:
            same.add((a, b))
    return T, O, pairs, same, sm


def compare(theirs, ours, his_val=None, our_val=None):
    """Sort every aligned place: same sign, same letter under another label, other letter, one-sided."""
    his_val, our_val = his_val or {}, our_val or {}
    T, O, pairs, same, sm = align(theirs, ours)
    top_his, top_our = {}, {}
    for (a, b), c in pairs.most_common():
        top_his.setdefault(a, b)
        top_our.setdefault(b, a)
    agree, same_value, split, differ, only = 0, 0, collections.Counter(), [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("equal", "replace") and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):
                p = (T[i1 + k][1], O[j1 + k][1])
                hv, ov = his_val.get(p[0]), our_val.get(p[1])
                if p in same and top_his[p[0]] == p[1] and top_our[p[1]] == p[0]:
                    agree += 1
                elif hv is not None and hv == ov:
                    same_value += 1
                elif p in same:
                    split[p] += 1
                else:
                    differ.append((O[j1 + k][0], p[0], p[1]))
        else:
            row = O[min(j1, len(O) - 1)][0]
            only.append((row, " ".join(s for _, s in T[i1:i2]), " ".join(s for _, s in O[j1:j2])))
    return {"ours": len(O), "theirs": len(T), "agree": agree, "same_value": same_value,
            "split": split, "differ": differ, "only": only}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--theirs", required=True, type=Path,
                        help="folder with prabal-rje's <record>_p<page>_signs.txt")
    args = parser.parse_args()
    for page, (folder, prefix) in PAGES.items():
        r = compare(read_rows(args.theirs / f"{page}_signs.txt"),
                    read_rows(folder / "signs.txt", prefix),
                    his_values(args.theirs / f"{page}_key-sheet-R5347.tsv"), our_values(folder))
        n = r["ours"]
        print(f"{page}: ours {n} signs, his {r['theirs']}; same sign {r['agree']}, "
              f"same letter under another label {r['same_value']} "
              f"({100 * (r['agree'] + r['same_value']) / n:.1f}% together); "
              f"a shape he merged and we split {sum(r['split'].values())}; "
              f"other differences {len(r['differ'])}; one-sided places {len(r['only'])}")
        for (a, b), c in sorted(r["split"].items()):
            print(f"  class: his {a}, ours {b}: {c}")
        for row, a, b in r["differ"]:
            print(f"  {row}: his {a}, ours {b}")
        for row, a, b in r["only"]:
            print(f"  {row}: his [{a}], ours [{b}]")


if __name__ == "__main__":
    main()
