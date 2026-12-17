"""Control for line 4: try all 120 ways of giving the five dot counts to the five vowels and count Latin words
(lang/lexicons/la). Run: python control.py"""
import gzip
import itertools
import json
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("replay", HERE / "replay.py")
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)
lex = json.load(gzip.open(HERE.parent.parent / "lang" / "lexicons" / "la.json.gz", "rt", encoding="utf-8"))
lex = set(lex) if isinstance(lex, list) else set(lex)
words = dict(replay.mechanical())["L4"]
scores = {}
for perm in itertools.permutations("aeiou"):
    k = {f"•{i + 1}": v for i, v in enumerate(perm)}
    scores["".join(perm)] = sum("".join(k.get(u, u) for u, _ in w) in lex for w in words)
best = sorted(scores.items(), key=lambda x: -x[1])
print("a-e-i-o-u in order:", scores["aeiou"], "of", len(words), "Latin words")
print("best other orders:", [b for b in best if b[0] != "aeiou"][:3])
