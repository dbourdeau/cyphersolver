"""Repack the two St Petersburg wires and compare them with their witnesses."""
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIHAN = HERE / "inputs" / "Unihan_subset.txt"


def four_digit_groups(wire):
    stream = (HERE / "inputs" / f"sa_{wire}_rows.txt").read_text().split()
    digits = "".join(stream)
    if not digits.isascii() or not digits.isdecimal() or len(digits) % 4:
        raise ValueError(f"Cannot repack archived digit stream for {wire}")
    return [digits[i:i+4] for i in range(0, len(digits), 4)]


def public_tables():
    tables = {label: defaultdict(set) for label in ("kTaiwanTelegraph", "kMainlandTelegraph")}
    for line in UNIHAN.read_text(encoding="utf-8").splitlines():
        if not line.startswith("U+"):
            continue
        point, relation, digits = line.split("\t")
        if relation in tables:
            for code in digits.split():
                tables[relation][code].add(chr(int(point[2:], 16)))
    return tables


def constant_shift_trials(cipher, witnessed, table):
    inverse = defaultdict(set)
    for number, letters in table.items():
        for letter in letters:
            inverse[letter].add(number)
    modular = Counter()
    separate_digits = Counter()
    for number, letter in zip(cipher, witnessed):
        modular.update({(int(number) - int(public)) % 10000 for public in inverse[letter]})
        separate_digits.update({
            "".join(str((int(wire) - int(original)) % 10) for wire, original in zip(number, public))
            for public in inverse[letter]
        })
    return max(modular.values(), default=0), max(separate_digits.values(), default=0)


codes_short = four_digit_groups(2199)
codes_long = four_digit_groups(2049)
clear = (HERE / "inputs" / "sa_2199_clear.txt").read_text(encoding="utf-8").strip()
assert len(codes_short) == len(clear) == 23
assert len(codes_long) == 56
learned = dict(zip(codes_short, clear))
assert len(learned) == 23
tables = public_tables()
print("2199 position\tcode\tclear\tTW\tCN")
for pos, (code, char) in enumerate(zip(codes_short, clear), 1):
    variants = ["".join(sorted(table[code])) or "—" for table in tables.values()]
    print(pos, code, char, *variants, sep="\t")
for label, table in tables.items():
    hits = sum(char in table.get(code, ()) for code, char in zip(codes_short, clear))
    print(f"{label} 2199 exact {hits}/{len(clear)}")
    mod, digit = constant_shift_trials(codes_short[1:], clear[1:], table)
    print(f"{label} exploratory best constant offset on 22 body units: {mod}/22 with carries; {digit}/22 digitwise")
prefix = next((i for i, pair in enumerate(zip(codes_long, codes_short)) if pair[0] != pair[1]), len(codes_short))
print(f"Same opening {prefix} units: {' '.join(codes_long[:prefix])} → {clear[:prefix]}")
print("2049 with 2199-only map:", "".join(learned.get(code, "□") for code in codes_long))
extra = [(i, code, learned[code]) for i, code in enumerate(codes_long[prefix:], prefix + 1) if code in learned]
print("Additional matches outside the opening, inferred:", extra)
for label, table in tables.items():
    print(f"2049 {label} direct:", "".join(sorted(table[code])[0] if table[code] else "□" for code in codes_long))
