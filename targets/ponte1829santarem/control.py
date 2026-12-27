"""Consistency test. Keep the words and shuffle the numbers of the spelled groups among all their places (2000 times): how often does every
number still stand for one letter only? It tests whether the repeated numbers agree with the words; it does not show that no other words fit.
Run: python control.py"""
import importlib.util, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py"); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
pairs = [(u, v) for _, ws in rp.mechanical() for w in ws for u, v in w if v and len(v) == 1]
nums = [u for u, _ in pairs]; lets = [v for _, v in pairs]
def clashes(ns):
    d = {}
    for n, l in zip(ns, lets): d.setdefault(n, set()).add(l)
    return sum(len(s) - 1 for s in d.values())
rng = random.Random(1); null = []
for _ in range(2000):
    s = nums[:]; rng.shuffle(s); null.append(clashes(s))
print(f"{len(nums)} numbers, {len(set(nums))} different, {len(nums) - len(set(nums))} repeats; clashes with the real order {clashes(nums)}; shuffled: mean {sum(null)/len(null):.1f}, least {min(null)}, none in {sum(x == 0 for x in null)} of 2000")
