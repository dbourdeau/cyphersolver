"""Matched control for the key: how many of the 15 fully legible cipher words read as English words under the key,
against random one-to-one keys of the same signs (the 18 valued signs permuted among the key's 18 letters).
Word list: lang/lexicons/en.json.gz. Run from the repository root or this folder: python control.py"""
import gzip
import json
import random
import re
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)

lex = json.load(gzip.open(ROOT / "lang" / "lexicons" / "en.json.gz", "rt", encoding="utf-8"))
lex = set(lex) if isinstance(lex, list) else set(lex.keys())
# Greycourt (a place name) is not in the list and is not added, so it cannot help the real key.

words = [w for w in replay.mechanical()[0][1] if all(s != "?" for s, _ in w)]
signs = sorted({s for w in words for s, _ in w})
key = replay.key()
letters = [key[s] for s in signs]


def score(k):
    return sum("".join(k[s] for s, _ in w) in lex for w in words)


real = score(key)
rng = random.Random(5315)
null = []
for _ in range(10000):
    perm = letters[:]
    rng.shuffle(perm)
    null.append(score(dict(zip(signs, perm))))
mean = sum(null) / len(null)
sd = (sum((x - mean) ** 2 for x in null) / len(null)) ** 0.5
print(f"{len(words)} legible words; key reads {real} as English words (Greycourt not in the list)")
print(f"random keys (10,000, seed 5315): mean {mean:.2f}, sd {sd:.2f}, max {max(null)}, reaching {real}: {sum(x >= real for x in null)}")
print(f"z = {(real - mean) / sd:.1f}")
