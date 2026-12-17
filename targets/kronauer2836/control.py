"""Control: does a random key do as well as key.tsv? For each alphabet (28r signs, 24r strokes) give the cipher signs a
random permutation of the same letter values, and count reading words (holes excluded) whose key output matches,
allowing the declared b/p and u/v alternatives. 5000 random keys. Run: python control.py"""
import importlib.util
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

base = rp.key()
pairs = {}
for lab, words in rp.mechanical():
    rw = rp.reading()[lab].split()
    pairs[lab] = [(us, rp.fold(r)) for us, r in zip(words, rw) if "#" not in r]


def score(lab, k):
    hit = 0
    for us, r in pairs[lab]:
        if len(us) == len(r) and all(c == k[u] or (k[u] == base[u] and c in rp.POLYPHONY.get(u, [])) for (u, _), c in zip(us, r)):
            hit += 1
    return hit


rng = random.Random(2836)
for lab, prefix in (("28r", ("S", "D")), ("24r", None)):
    signs = sorted({u for us, _ in pairs[lab] for u, _ in us})
    real = score(lab, base)
    vals = [base[s] for s in signs]
    null = []
    for _ in range(5000):
        rng.shuffle(vals)
        k = dict(base)
        k.update(zip(signs, vals))
        null.append(score(lab, k))
    n = len(pairs[lab])
    print(f"{lab}: key.tsv {real}/{n} words; 5000 random keys: mean {sum(null)/len(null):.2f}, max {max(null)}, "
          f"at or above real: {sum(x >= real for x in null)}")
