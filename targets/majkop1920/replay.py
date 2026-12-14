"""Replay of the MAJKOP radiogram no. 1 decode (catalogue 7094, issue #2169, ragEWHeG).

Run:  python replay.py            (from this folder; reads ciphertext.tsv, writes nothing)
  1. rebuilds the 3x10 code table from the key word MAJKOP (i for the short i) by the contributor's rule and checks it
     against his table (the rule's source, CAW I.301.8.631 part 1 p. 80, has NOT been checked in this repository);
  2. subtracts the additive 164320 / 023461 (alternating, one per six-digit group, from the first digit) pair by pair
     mod 100 and looks every pair up in the table;
  3. counts the readable pairs that land in 01-29, for the stated phase and for the other five starting phases of the
     two-line additive;
  4. prints the letters per group and the group-by-group reading.
The tape repairs are the contributor's conjectures on one group each: 24489 -> 294489 (a 9 lost), 44489 -> ?44489 (first
digit lost). 267.22 keeps an unread digit. They are applied here and flagged in the output."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALPHA = list("абвгдежзиклмнопрстуфхцчшщьыюя")  # 29 letters, ь before ы (as the contributor's table needs)
TABLE = {  # the contributor's table (issue #2169)
    1:'м',2:'б',3:'з',4:'у',5:'щ',6:'ш',7:'т',8:'ж',9:'п',10:'а',11:'в',12:'л',13:'ф',14:'ь',15:'я',16:'ч',17:'с',18:'е',
    19:'о',20:'и',21:'г',22:'н',23:'х',24:'ы',25:'ю',26:'ц',27:'р',28:'д',29:'к'}
KEYS = ("164320", "023461")
REPAIR = {29: ("24489", "294489"), 25: ("44489", "?44489")}  # group index -> (printed, restored)


def build_table(word="маикоп", width=6):
    letters = list(dict.fromkeys(word)) + [c for c in ALPHA if c not in word]
    assert len(letters) == 29
    rows = [letters[i:i + width] for i in range(0, 29, width)]
    starts, step = [1, 10, 20, 29, 19, 9], [1, 1, 1, -1, -1, -1]
    table = {}
    for c in range(width):
        col = [r[c] for r in rows if c < len(r)]
        for k, ch in enumerate(col):
            table[starts[c] + step[c] * k] = ch
    return table


def groups():
    lines = [l for l in (HERE / "ciphertext.tsv").read_text(encoding="utf-8").splitlines() if not l.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    out = []
    for r in rows:
        i, d = int(r["group_index"]), r["digits"]
        if i in REPAIR:
            assert d == REPAIR[i][0]
            d = REPAIR[i][1]
        out.append(d)
    return out


def decode(gs, phase=0, table=TABLE):
    res = []
    for i, g in enumerate(gs):
        key = KEYS[(i + phase) % 2]
        pairs = [g[j:j + 2] for j in range(0, len(g), 2)]
        row = []
        for j, p in enumerate(pairs):
            if "?" in p:
                row.append((p, None, "?"))
                continue
            v = (int(p) - int(key[2 * j:2 * j + 2])) % 100
            row.append((p, v, table.get(v, "#")))
        res.append(row)
    return res


def main():
    built = build_table()
    assert built == TABLE, "rule does not give the contributor's table"
    print("table rebuilt from the key word: identical to the contributor's table (29 cells)")
    gs = groups()
    assert len(gs) == 37
    total = inside = 0
    for phase in (0, 1):
        res = decode(gs, phase)
        pairs = [x for g in res for x in g if x[1] is not None]
        ok = sum(1 for p in pairs if 1 <= p[1] <= 29)
        print(f"phase {phase}: {ok} of {len(pairs)} readable pairs fall in 01-29")
        if phase == 0:
            total, inside = len(pairs), ok
    # other starting offsets inside the six-digit group (shift of the additive by one digit pair)
    best_other = 0
    for shift in range(1, 6):
        cat = "".join(KEYS[i % 2] for i in range(40))
        cat = cat[shift * 2 // 2 * 0 + shift:]
        ok = n = 0
        for i, g in enumerate(gs):
            for j in range(0, len(g), 2):
                p = g[j:j + 2]
                if "?" in p:
                    continue
                k = int(cat[6 * i + j:6 * i + j + 2])
                n += 1
                ok += 1 <= (int(p) - k) % 100 <= 29
        best_other = max(best_other, ok)
        print(f"additive shifted by {shift} digit(s): {ok} of {n} pairs in 01-29")
    res = decode(gs)
    print("\ngroup  printed -> letters")
    for i, (g, r) in enumerate(zip(gs, res)):
        print(f"{i:2d}  {g:<8}  {''.join(x[2] for x in r)}   ({' '.join(f'{x[1]:02d}' if x[1] is not None else '??' for x in r)})")
    text = "".join(x[2] for g in res for x in g)
    print("\n" + text)
    assert (total, inside) == (109, 109), (total, inside)
    rows = (HERE / "decryption.tsv").read_text(encoding="utf-8").splitlines()[1:]
    assert [r.split("	")[4] for r in rows] == ["".join(x[2] for x in g) for g in res], "decryption.tsv is out of date"
    print(f"\n{inside} of {total} readable pairs in 01-29 (chance for a random pair: 29%); best other additive shift: {best_other}")


if __name__ == "__main__":
    main()
