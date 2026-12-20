"""Replay of the letter key of Durham SAD.250/1/550 (Gordon to the Mudir of Dongola, 4 Nov 1884), with controls.

    python3 key_replay.py            check decryption.txt and reading.md against key.tsv and transcription.txt
    python3 key_replay.py --write    rewrite decryption.txt from key.tsv and transcription.txt

Standard library only; run from this folder. What it does:

1. decryption.txt is the unedited output of the core values of key.tsv on transcription.txt, group by group. A value
   whose status is "context" (it stands once and is read from the sentence alone) is not applied: it prints as [nn].
   The check rebuilds the file and counts the lines that differ from the committed one.
2. reading.md: the cipher words (bold, in its "## Reading" section) are compared letter by letter with the key output.
   A letter in [ ] must stand where the key output has a context value and must be that value's letter in key.tsv.
3. Two controls and the comparison with the table on SAD.250/1/81 (table_key.tsv).

The clear Arabic words of the leaf are not in transcription.txt; their places are in CLEAR below (clear_words.md).
"""
import csv
import pathlib
import random
import re
import sys
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent

# (row of transcription.txt, groups before the words): the clear words standing there on the leaf.
CLEAR = {
    (5, 2): "كما سبق التحرير",
    (9, 5): "عشره",
    (11, 3): "كل",
    (12, 3): "ومن",
    (15, 2): "وحيث ان",
    (16, 0): "المذكورين اخبرونا بانه لم يعطهم",
    (16, 4): "حال حضورهم لنا فنعطي لكل خمسة عشر جنيه بما فيه العشرة السالف ذكرها",
}
HELD_OUT = ["خمسه", "تمانيه", "جنيه", "انفار", "اجر"]   # words the key was not fitted on, or that repeat


def load_rows():
    rows = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            rows.append(line.split())
    return rows


def load_key():
    core, context, counts = {}, {}, {}
    lines = [l for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    for rec in csv.DictReader(lines, delimiter="\t"):
        (core if rec["status"] == "core" else context)[rec["value"]] = rec["letter"]
        counts[rec["value"]] = int(rec["n"])
    return core, context, counts


def decryption_text(rows, core):
    out = [
        "# Unedited output of the core values of key.tsv on transcription.txt, row by row (python3 key_replay.py --write).",
        "# [nn] = a value that stands once and has no core value (key.tsv, status context). < > = clear Arabic words on the",
        "# leaf at that place (clear_words.md); they are not cipher and the key is not applied to them. 89 gives two letters.",
        "# row\tgroups\tkey output",
    ]
    for i, row in enumerate(rows, 1):
        groups, text = [], []
        for j in range(len(row) + 1):
            if (i, j) in CLEAR:
                groups.append("<" + CLEAR[(i, j)] + ">")
                text.append(" <" + CLEAR[(i, j)] + "> ")
            if j < len(row):
                groups.append(row[j])
                text.append(core.get(row[j], "[" + row[j] + "]"))
        out.append(f"{i}\t{' '.join(groups)}\t{''.join(text).strip()}")
    return "\n".join(out) + "\n"


def reading_units(core, context):
    """The letters of the bold cipher words of reading.md's Reading section, as (letter, bracketed) pairs."""
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"^## Reading\b.*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    units = []
    for word in re.findall(r"\*\*(.+?)\*\*", m.group(1)):
        for part in re.findall(r"\[[^\]]*\]|[^\[\]]", word):
            if part.startswith("["):
                units.append((part[1:-1], True))
            else:
                units.append((part, False))
    return units


def fit(cipher, plain):
    """Share of groups explained by the best one-letter-per-value map of `plain` onto `cipher`."""
    table = defaultdict(Counter)
    for c, p in zip(cipher, plain):
        table[c][p] += 1
    return sum(max(cnt.values()) for cnt in table.values()) / len(cipher)


def main():
    rows = load_rows()
    core, context, counts = load_key()
    groups = [g for row in rows for g in row]
    seen = Counter(groups)
    print(f"transcription.txt: {len(groups)} groups, {len(seen)} distinct values")
    bad_n = [v for v in seen if counts.get(v) != seen[v]]
    print(f"key.tsv: {len(core)} core values, {len(context)} context values; "
          f"values missing from the key or with a wrong count: {len(bad_n)}")
    print(f"core key one letter per value and one value per letter: {len(set(core.values())) == len(core)}")
    n_core = sum(seen[v] for v in core)
    print(f"groups given a letter by the core key: {n_core} of {len(groups)}; left as [nn]: {len(groups) - n_core}")

    want = decryption_text(rows, core)
    path = HERE / "decryption.txt"
    if "--write" in sys.argv:
        path.write_text(want, encoding="utf-8")
        print("decryption.txt written")
    have = path.read_text(encoding="utf-8") if path.exists() else ""
    diff = sum(a != b for a, b in zip(want.splitlines(), have.splitlines())) + abs(
        len(want.splitlines()) - len(have.splitlines()))
    print(f"\n1. decryption.txt against the key output: {diff} differing lines")

    # 2. reading.md against the key output, letter by letter
    key_units = []
    for g in groups:
        if g in core:
            key_units.extend((ch, False, g) for ch in core[g])
        else:
            key_units.append((context[g], True, g))
    read = reading_units(core, context)
    flat_read = [(ch, b) for letter, b in read for ch in (letter if not b else [letter])]
    flat_key = []
    for letter, ctx, g in key_units:
        flat_key.append((letter, ctx))
    mism = 0
    if len(flat_read) != len(flat_key):
        mism += abs(len(flat_read) - len(flat_key))
    for (rl, rb), (kl, kc) in zip(flat_read, flat_key):
        if rl != kl or rb != kc:
            mism += 1
    marked = sum(1 for _, b in flat_read if b)
    print(f"2. reading.md cipher words against the key output: {mism} mismatches "
          f"({len(flat_read)} letters or bracketed letters; {marked} in [ ], one for each context value)")

    # 3. controls
    full = dict(core, **context)
    plain = [full[g] for g in groups]
    rng = random.Random(2939)
    real = fit(groups, plain)
    draws = []
    for _ in range(20000):
        s = groups[:]
        rng.shuffle(s)
        draws.append(fit(s, plain))
    draws.sort()
    print("\n3. controls")
    print(f"   a. the reading fitted to the groups by one letter per value: real order {real:.3f} (1.000 by "
          f"construction: it is the replay); 20000 shuffles of the same groups: median {draws[len(draws) // 2]:.3f}, "
          f"max {draws[-1]:.3f}, reaching the real value: {sum(d >= real for d in draws)}")

    def hits(key):
        t = "".join(key.get(g, "?") for g in groups)
        return sum(t.count(w) for w in HELD_OUT)

    letters, vals, best = list(core.values()), list(core), 0
    for _ in range(20000):
        perm = letters[:]
        rng.shuffle(perm)
        best = max(best, hits(dict(zip(vals, perm))))
    print(f"   b. held-out words ({', '.join(HELD_OUT)}) found in the core key output: {hits(core)}; "
          f"best of 20000 random reassignments of the same letters to the same values: {best}")

    # 4. layout and the Durham table
    print("\n4. core key on the digit grid (first digit down, second across)")
    cols = "2456789"
    print("        " + "    ".join(cols))
    for r in "1235678":
        print(f"     {r}  " + "   ".join(f"{core.get(r + c, '.'):>2}" for c in cols))
    n1 = n2 = both = 0
    with open(HERE / "table_key.tsv", encoding="utf-8") as fh:
        for rec in csv.DictReader(fh, delimiter="\t"):
            mine = [k for k, v in core.items() if v == rec["arabic"]]
            if mine:
                both += 1
                n1 += rec["n1"] == mine[0]
                n2 += rec["n2"] == mine[0]
    print(f"   SAD.250/1/81 (table_key.tsv): of {both} letters in both, column N1 agrees on {n1}, N2 on {n2}")

    ok = diff == 0 and mism == 0 and not bad_n
    print("\nresult:", "replay clean, 0 mismatches" if ok else "MISMATCH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
