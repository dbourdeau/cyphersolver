"""Twenty rules already written for Chinese telegrams of 1926-1927, applied as they stood: public number -> group or None.

Take n - 1 (n itself for 005, 023 and PUBLIC) and split it into page (hundreds), tens and units; each part is renumbered.
005 and 009 use the page tables of research/taiwan_00007_1927 (kept in tables_5700.tsv).
"""
import csv
from pathlib import Path

T = {}
with open(Path(__file__).resolve().parent / "tables_5700.tsv", encoding="utf-8") as h:
    for r in csv.DictReader(h, delimiter="\t"):
        T.setdefault((r["item"], r["part"]), {})[int(r["public"])] = r["written"]


def split(n):
    m = n - 1
    return m // 100, m // 10 % 10, m % 10


def make(page, tens, units, last, swap=False):
    """page: function giving two digits or None; tens, units: ten-digit tables; last: last page covered."""
    def f(n):
        p, t, u = split(n)
        if n < 1 or p > last:
            return None
        a = page(p)
        return a if a is None else a + (units[u] + tens[t] if swap else tens[t] + units[u])
    return f


d2 = lambda x: f"{x:02d}"


def xiang(p):
    a, b = p // 2 // 9, p // 2 % 9
    if a > 4:
        return None
    return "79684"[a] + str(b + 1) if p % 2 == 0 else (str(9 - b) + "0" if a == 0 else "5213"[a - 1] + str(9 - b))


def wei(p):
    q = p + 1 + (p > 28)
    return None if q > 79 else "23987654"[q // 10] + str(q % 10)


def jing(n):
    p, t, u = split(n)
    if n < 1 or p > 89:
        return None
    a = (p + 1) * 10 + 9 if p <= 8 else (p - 8) * 10 if p <= 17 else ((p - 18) // 8 + 1) * 10 + 8 - (p - 18) % 8
    return d2(a) + ("1920685347", "8751243069")[p % 2][t] + ("3692580147", "1372584609")[p % 2][u]


def da(n):
    p, t, u = split(n)
    e = "8642013579"
    return None if n < 1 or p > 96 else d2(96 - p) + (e if p % 2 == 0 else "9753102468")[t] + e[u]


def li(p):
    for a, b, c in ((0, 9, 31), (10, 18, 91), (19, 28, 51), (29, 38, 41), (39, 48, 21), (49, 57, 12), (58, 67, 81), (68, 77, 1)):
        if a <= p <= b:
            return d2(c + p - a)


def lin(n):
    p = n // 100
    q = p + 70 if p < 30 else 69 - p if p < 70 else 113 - p if p < 74 else None
    return None if q is None else d2(q) + d2(n % 100)


def same_two(n):
    page = T["005", "page"].get(n // 100)
    return page and page + d2(n % 100)


S = "0864213579"
P19 = "0564738291"
t9 = lambda k: "".join(T["009", k][i] for i in range(10))
RULES = {
    "public code": lambda n: f"{n:04d}",
    "革密": make(lambda p: "68471352"[p // 9 - 1] + str(p % 9 + 1) if p >= 9 else "897654321"[p] + "0", S, S, 80, True),
    "新革密": make(lambda p: d2(90 - p), "2609814735", S, 90, True),
    "戰密": make(lambda p: str(p // 9) + str(p % 9 + 1) if p >= 9 else "0" + str(9 - p), "0759368142", "0975324681", 89),
    "相密": make(xiang, "3428071695", "0824359617", 99, True),
    "帷密": make(wei, "1067892354", "4532987601", 99),
    "集密": make(lambda p: str(9 - p // 10) + str((p + 1) % 10 if p < 10 else p % 10), "1435870692", "2365870914", 99),
    "平密": make(lambda p: str(p // 9 + 1) + str(p % 9 + 1), "0864297531", "2468013579", 80),
    "參密": make(lambda p: "97531864"[p // 10] + "1234567890"[p % 10], "0864297531", "1357924680", 79, True),
    "019": make(lambda p: str(9 - (p + 1) // 9) + "987653210"[(p + 1) % 9], P19, P19, 88),
    "023": lin,
    "027 京密": jing,
    "031 達密": da,
    "039": make(li, "4706253198", "0975324681", 99),
    "002": make(lambda p: d2(66 + p if p < 10 else (75 - p) % 100), "9358614027", "8635190472", 79, True),
    "005": same_two,
    "006": make(lambda p: d2(p + (31 if p < 39 else 51 if p < 49 else -39 if p < 70 else 11)), "7650198423", "3248910567", 79),
    "007": make(lambda p: d2((41, 40, 21, 60, 61, 80, 81, 99)[p // 10] + (-1) ** (p // 10) * (p % 10)), "0975324681", "6853914027", 79),
    "009": make(lambda p: T["009", "page"].get(p), t9("tens"), t9("units"), 99),
    "010": make(lambda p: d2((54 if p < 46 else 144) - p), "4706253198", "3519287460", 79),
}
OWN = {"002": "002", "005": "005", "006": "006", "007": "007", "008": "007", "009": "009", "010": "010", "013": "public code"}
