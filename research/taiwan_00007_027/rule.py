"""The 京密 code of two telegrams of April 1927 as a renumbering of the public Chinese telegraph code.

encode(n): public number (1 to 9000) -> four-digit group. decode(g): group -> public number as four digits, or None.

    python rule.py 6511        6511 -> 6171
    python rule.py -d 6171     6171 -> 6511
"""
import sys

# m = n - 1; page p = hundreds of m. First tuple entry: even pages; second: odd pages.
TENS = ("1920685347", "8751243069")    # digit 3, indexed by the tens digit of m
UNITS = ("3692580147", "1372584609")   # digit 4, indexed by the units digit of m


def page(p):
    if p <= 8:
        return (p + 1) * 10 + 9
    if p <= 17:
        return (p - 8) * 10
    return ((p - 18) // 8 + 1) * 10 + 8 - (p - 18) % 8


def encode(n):
    m = int(n) - 1
    if not 0 <= m < 9000:
        return None
    p, t, u = m // 100, m // 10 % 10, m % 10
    return f"{page(p):02d}{TENS[p % 2][t]}{UNITS[p % 2][u]}"


INVERSE = {encode(n): f"{n:04d}" for n in range(1, 9001)}


def decode(g):
    return INVERSE.get(g)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    f = decode if args[0] == "-d" else encode
    for a in args[f is decode:]:
        print(a, "->", f(a))
