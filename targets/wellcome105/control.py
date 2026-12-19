"""Controls for the Wellcome MS.105 key. Run: python control.py
1. Random keys: give the 12 valued signs a random permutation of the same 12 letters and count the cipher words of the
   replay line that come out exactly (holes excluded). 5000 keys, seed 3900.
2. Held-out split: fix only the 7 signs used in Recipe 1 (lines 1-8) and print what they give, unchanged, in the cipher
   words of Recipes 2-4, which were not used to set them."""
import importlib.util
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

base = {u: v for u, v in rp.key().items() if v}
words = rp.mechanical()[0][1]
reading = rp.reading()["101v"].split()
pairs = [(us, r) for us, r in zip(words, reading) if "#" not in r and "[" not in r]

def score(k):
    return sum(all(k.get(u) == c for (u, _), c in zip(us, r)) for us, r in pairs)

real = score(base)
signs, vals = list(base), list(base.values())
rng = random.Random(3900)
null = []
for _ in range(5000):
    rng.shuffle(vals)
    null.append(score(dict(zip(signs, vals))))
print(f"1. key.tsv gives {real}/{len(pairs)} fully read cipher words; 5000 random keys: mean {sum(null)/len(null):.3f}, "
      f"max {max(null)}, at or above real: {sum(x >= real for x in null)}")

r1 = {u for us in words[:5] for u, _ in us}
k1 = {u: base[u] for u in r1 if u in base}
out = [''.join(k1.get(u, '_') for u, _ in us) for us in words[5:]]
print(f"2. Recipe 1 signs ({len(k1)}: {''.join(sorted(k1.values()))}) applied to Recipes 2-4: " + " ".join(out))
