"""Statistical null control for zhubry1945 (Catalogue #13075).

Tests the accounting balance equation (opening a + received b - expended v == closing g)
across all 19 multi-row columns of UPA unit "Zhubry" (acdvr-31-12-021 / -022) under:
  1. True rule: strip 3 leading dummy digits -> 18/19 columns balance (III-d col. 2 does not: 3 - 2.5 against 1.50).
  2. Alternative fixed-strip rules (strip 0, 1, 2, 4 leading digits; strip 1..3 trailing digits).
  3. 5,000 random per-cell digit-window draws (null distribution of accidental balances).
"""
import math
import os
import random

BALANCE_COLS = [
    ("III-a", "1",  None,     "257150", "638150", None),
    ("III-a", "2",  None,     "35880",  "79565",  "87015"),
    ("III-a", "3",  None,     "20013",  "1108",   "5075"),
    ("III-a", "4",  None,     "93165",  "77365",  None),
    ("III-a", "10", "5064",   "99220",  "69118",  "4106"),
    ("III-a", "13", "7247",   None,     "2794",   "7633"),
    ("III-a", "15", "6009",   None,     "5787",   "6022"),
    ("III-b", "1",  "27822",  None,     "93718",  "5764"),
    ("III-b", "2",  "3823",   "93718",  None,     "38721"),
    ("III-b", "3",  "35222",  None,     None,     "57622"),
    ("III-b", "4",  "7893",   None,     None,     "9103"),
    ("III-d", "1",  "6266",   None,     "7894",   "4622"),
    ("III-d", "2",  "2763",   None,     "6372.5", "3711.50"),
    ("III-d", "3",  "327500", None,     "400300", "467200"),
    ("III-d", "5",  "65420",  None,     "73820",  None),
    ("III-d", "7",  "37725",  None,     "46325",  None),
    ("III-d", "13", "3168",   None,     "6411",   "7687"),
    ("III-d", "19", "46425",  None,     "76915",  "35710"),
    ("III-d", "21", None,     "97215",  "46910",  "7735"),
]

def val_strip(s, k, from_end=False):
    if s is None:
        return 0.0
    sub = s[:-k] if (from_end and k > 0) else s[k:]
    if not sub or sub == ".":
        return None
    try:
        return float(sub)
    except ValueError:
        return None

def count_balanced(fn):
    ok = 0
    for _, _, a, b, v, g in BALANCE_COLS:
        vals = [fn(x) for x in (a, b, v, g)]
        if any(x is None for x in vals):
            continue
        if abs((vals[0] + vals[1] - vals[2]) - vals[3]) < 1e-6:
            ok += 1
    return ok

def main():
    true_ok = count_balanced(lambda s: val_strip(s, 3))
    print(f"True rule (strip 3 leading dummy digits): {true_ok}/{len(BALANCE_COLS)} columns balance")
    for k in (0, 1, 2, 4):
        print(f"  Alt strip {k} leading digits:  {count_balanced(lambda s, k=k: val_strip(s, k))}/{len(BALANCE_COLS)}")
    for k in (1, 2, 3):
        print(f"  Alt strip {k} trailing digits: {count_balanced(lambda s, k=k: val_strip(s, k, True))}/{len(BALANCE_COLS)}")

    rng = random.Random(19450503)
    trials = 5000
    # Null: shuffle the decoded values across rows/columns of the same digit length
    nulls = []
    for _ in range(trials):
        ok = 0
        for _, _, a, b, v, g in BALANCE_COLS:
            # Replace each non-None cell's last digits with uniform random digits of same length
            vals = []
            for s in (a, b, v, g):
                if s is None:
                    vals.append(0.0)
                else:
                    sub = s[3:]
                    if "." in sub:
                        ip, fp = sub.split(".")
                        r = float("".join(str(rng.randint(0, 9)) for _ in ip) + "." + "".join(str(rng.randint(0, 9)) for _ in fp))
                    else:
                        r = float("".join(str(rng.randint(0, 9)) for _ in sub))
                    vals.append(r)
            if abs((vals[0] + vals[1] - vals[2]) - vals[3]) < 1e-6:
                ok += 1
        nulls.append(ok)
    mean = sum(nulls) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in nulls) / trials)
    z = (true_ok - mean) / sd
    ex = sum(1 for x in nulls if x >= true_ok)
    print(f"Null (5000 random same-width tables): mean={mean:.4f}, sd={sd:.4f}, max={max(nulls)}, z={z:.2f}, exceed={ex}/{trials}")
    assert true_ok == 18 and z > 10.0 and ex == 0
    print("PASS: 18/19 accounting balance separates decisively from null.")

if __name__ == "__main__":
    main()
