"""Order test for targets/delallave1911.

If the numbers come from a list of syllables in alphabetical order, the values sorted by number are in
alphabetical order. The test counts the longest run in order (longest increasing subsequence) among the
28 numbers and compares it with 100,000 random orders of the same values. No network, seed=1911.
"""
import bisect
import random

import replay

key = replay.load_key()
vals = [key[k] for k in sorted(key, key=int)]


def lis(seq):
    tails = []
    for x in seq:
        i = bisect.bisect_left(tails, x)
        tails[i:i + 1] = [x]
    return len(tails)


true = lis(vals)
rng = random.Random(1911)
null = []
for _ in range(100000):
    s = vals[:]
    rng.shuffle(s)
    null.append(lis(s))
print("values in order of number:", " ".join(vals))
print(f"longest run in alphabetical order: {true} of {len(vals)}")
print(f"100,000 random orders: mean {sum(null) / len(null):.2f}, max {max(null)}, as long or longer: {sum(n >= true for n in null)}")
