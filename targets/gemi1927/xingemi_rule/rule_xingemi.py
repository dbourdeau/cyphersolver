"""The 新革密 code of 1927 telegrams as a renumbering of the public telegraph code (formula frozen on 30 December 2026).

encode(n): public number (1 to 9000) -> four-digit group. decode(g): group -> public number as four digits, or None.

    python rule_xingemi.py 6511        6511 -> 2506
    python rule_xingemi.py -d 2506     2506 -> 6511
"""
import sys

UNITS = "0864213579"     # digit 3, indexed by the units digit of n-1
TENS = "2609814735"      # digit 4, indexed by the tens digit of n-1


def encode(n):
    m = int(n) - 1
    if not 0 <= m < 9000:
        return None
    return f"{90 - m // 100:02d}{UNITS[m % 10]}{TENS[m // 10 % 10]}"


def decode(g):
    if len(g) != 4 or not (g.isascii() and g.isdigit()) or not 1 <= int(g[:2]) <= 90:
        return None
    return f"{(90 - int(g[:2])) * 100 + TENS.index(g[3]) * 10 + UNITS.index(g[2]) + 1:04d}"


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    f = decode if args[0] == "-d" else encode
    for a in args[f is decode:]:
        print(a, "->", f(a))
