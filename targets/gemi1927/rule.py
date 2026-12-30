"""The 1927 革密 telegraph code of these telegrams as a renumbering of the public telegraph code.

encode(n): public number (int or four-digit string) -> four-digit group, or None above 8100 (the rule says nothing there).
decode(g): four-digit group -> public number as a four-digit string, or None if the rule never makes that group.

    python rule.py 6511        6511 -> 5308
    python rule.py -d 5308     5308 -> 6511
"""
import sys

DIGIT = "0864213579"     # used for the last two digits, indexed by a digit of n-1
HIGH = "?68471352"      # digit 1 when p >= 9, indexed by p div 9 (1 to 8)
LOW = "897654321"        # digit 1 when p < 9, indexed by p; digit 2 is then 0


def encode(n):
    m = int(n) - 1
    p = m // 100
    if m < 0 or p > 80:
        return None
    head = LOW[p] + "0" if p < 9 else HIGH[p // 9] + str(p % 9 + 1)
    return head + DIGIT[m % 10] + DIGIT[m // 10 % 10]      # units, then tens


def decode(g):
    if len(g) != 4 or not (g.isascii() and g.isdigit()) or g[0] == "0":
        return None
    if g[1] == "0":
        p = LOW.index(g[0])
    elif g[0] == "9":
        return None
    else:
        p = HIGH.index(g[0]) * 9 + int(g[1]) - 1
    return f"{p * 100 + DIGIT.index(g[3]) * 10 + DIGIT.index(g[2]) + 1:04d}"


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    f = decode if args[0] == "-d" else encode
    for a in args[f is decode:]:
        print(a, "->", f(a))
