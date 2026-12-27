"""Control: shuffle the attested key values of the single letters among their numbers (2000 times) and count the spelled words
(three signs or more, all of them single letters) that still come out as in reading.md. Words written with a word code are not counted. Run: python control.py"""
import importlib.util, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py"); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
base = {u: v for u, v in rp.key().items() if len(v) == 1}
runs = [[(u, v) for u, v in w if v != ""] for _, ws in rp.mechanical() for w in ws]  # empty numbers left out
words = [([u for u, _ in w], "".join(v for _, v in w)) for w in runs if len(w) > 2 and all(u in base for u, _ in w)]
spans = " ".join(rp.reading().values()).replace("v", "u").split()
words = [(us, p) for us, p in words if p.replace("v", "u") in spans]
def score(t): return sum("".join(t[u] for u in us) == p for us, p in words)
rng = random.Random(1); null = []; us = list(base)
for _ in range(2000):
    vs = [base[u] for u in us]; rng.shuffle(vs); null.append(score(dict(zip(us, vs))))
print(f"spelled words with the real key: {score(base)} of {len(words)}; 2000 shuffled keys: mean {sum(null)/len(null):.2f}, most {max(null)}")
