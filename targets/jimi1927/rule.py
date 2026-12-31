"""The 集密 code of telegram 118-010100-0048-047 (1927) as a renumbering of the public telegraph code.

encode(n): public number -> four-digit group. decode(g): group -> public number as four digits, or None.

    python rule.py 6511        6511 -> 3542
    python rule.py -d 3542     3542 -> 6511
"""
import sys

TENS = "1435870692"      # digit 3, indexed by the tens digit of n-1
UNITS = "2365870914"     # digit 4, indexed by the units digit of n-1


def encode(n):
    m = int(n) - 1
    p = m // 100
    if not 0 <= p <= 99:
        return None
    second = (p + 1) % 10 if p < 10 else p % 10
    return f"{9 - p // 10}{second}{TENS[m // 10 % 10]}{UNITS[m % 10]}"


def decode(g):
    if len(g) != 4 or not (g.isascii() and g.isdigit()):
        return None
    a = 9 - int(g[0])
    b = (int(g[1]) - 1) % 10 if a == 0 else int(g[1])
    return f"{(10 * a + b) * 100 + TENS.index(g[2]) * 10 + UNITS.index(g[3]) + 1:04d}"


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    f = decode if args[0] == "-d" else encode
    for a in args[f is decode:]:
        print(a, "->", f(a))
