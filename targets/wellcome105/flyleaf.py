"""Test the front-flyleaf sign list (flyleaf.tsv) as an alphabet: the medieval Latin order a b c d e f g h i k l m n o p q
r s t u x (no j, v, w), one sign per letter. Count how many signs whose 101v value is known (key.tsv, before the flyleaf
was used) sit at their letter's place, and compare with 100,000 random orders of the same 21 signs.
Run: python flyleaf.py"""
import csv, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = [r for r in csv.DictReader((l for l in (HERE / 'flyleaf.tsv').read_text(encoding='utf-8').splitlines() if not l.startswith('#')), delimiter='\t')]
key = {r['cipher']: r['plain'] for r in csv.DictReader((HERE / 'key.tsv').read_text(encoding='utf-8').splitlines(), delimiter='\t')}
key.pop('SX', None)  # SX's value comes from the flyleaf itself: leave it out of the test
key = {k: v for k, v in key.items() if v}
signs = [r['key_sign'].rstrip('*') for r in rows]
alpha = [r['alphabet_letter'] for r in rows]
def score(order):
    return sum(1 for s, a in zip(order, alpha) if s in key and key[s] == a)
real = score(signs)
known = sum(1 for s in signs if s in key)
rng = random.Random(3900); null = []
for _ in range(100000):
    o = signs[:]; rng.shuffle(o); null.append(score(o))
print(f"101v letters with a value (SX left out): {len(set(key.values()))}; their 101v sign appears in the list: {known}; at its letter's place: {real}")
print("letters whose flyleaf form differs from the 101v form: " + ", ".join(sorted(set(key.values()) - {key[s] for s in signs if s in key})))
print(f"100,000 shuffles: mean {sum(null)/len(null):.2f}, max {max(null)}, >= {real}: {sum(n >= real for n in null)}")
print("SX (circle with a cross) is at place 17 = r")
