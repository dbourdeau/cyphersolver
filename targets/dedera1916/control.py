"""Control: does a random key do as well as key.tsv? Give the 10 cipher signs a random permutation of the same 10
letters (keeping the declared d/b and k/h/g alternatives with their sign) and count, among the words that contain at
least one cipher sign, those whose key output matches reading.md. 2000 random keys. Run: python control.py"""
import importlib.util
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
rp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rp)

base = rp.key()
signs = sorted(base)
pairs = []
for label, words in rp.mechanical():
    rw = [w for w in rp.reading()[label].split() if rp.fold(w.replace("[", "").replace("]", ""))]
    for us, r in zip(words, rw):
        if set(r) == {"#"} or "[" in r or not any(u in base for u, v in us):
            continue
        pairs.append((us, rp.fold(r)))


def score(k):
    alts = {s: {rp.fold(k[s])} for s in signs}
    for s, extra in rp.POLYPHONY.items():
        alts[s] |= {rp.fold(x) for x in extra} if k[s] == base[s] else set()
    hit = 0
    for us, r in pairs:
        if len(us) == len(r) and all((c == rp.fold(v)) if u not in alts else (c in alts[u]) for (u, v), c in zip(us, r)):
            hit += 1
    return hit


real = score(base)
rng = random.Random(7128)
vals = [base[s] for s in signs]
null = []
for _ in range(2000):
    rng.shuffle(vals)
    null.append(score(dict(zip(signs, vals))))
mean = sum(null) / len(null)
sd = (sum((x - mean) ** 2 for x in null) / len(null)) ** 0.5
print(f"key.tsv: {real} of {len(pairs)} words with cipher signs match the reading")
print(f"2000 random keys: mean {mean:.2f}, sd {sd:.2f}, max {max(null)}; z = {(real - mean) / sd:.1f}")
