"""The 1926 平密 code (Wang Zhiping to Yan Xishan) as a renumbering of the public telegraph code.

encode(n): public number (int or four-digit string) -> four-digit 平密 group, or None above 8100 (not attested).
decode(g): four-digit 平密 group -> public number as a four-digit string, or None if a first or second digit is 0.

    python rule.py 6511        6511 -> 8382
    python rule.py -d 8382     8382 -> 6511
"""
import sys

THIRD = "0864297531"    # indexed by the tens digit of n-1
FOURTH = "2468013579"   # indexed by the units digit of n-1


def encode(n):
    m = int(n) - 1
    p = m // 100
    if m < 0 or p > 80:
        return None
    return f"{p // 9 + 1}{p % 9 + 1}{THIRD[m // 10 % 10]}{FOURTH[m % 10]}"


def decode(g):
    if len(g) != 4 or not g.isdigit() or "0" in g[:2]:
        return None
    p = (int(g[0]) - 1) * 9 + int(g[1]) - 1
    return f"{p * 100 + THIRD.index(g[2]) * 10 + FOURTH.index(g[3]) + 1:04d}"


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    f = decode if args[0] == "-d" else encode
    for a in args[f is decode:]:
        print(a, "->", f(a))
