"""Independent check of the grid offset conditional on the small signs. Run from repo root."""
import random
import sys

from decode import key, root
sys.path.insert(0, str(root.parents[1]))
from lang import lm

model = lm.load("fr-grand-siecle")
# Use unobserved slots as placeholders, not claims about the lost key.
units = [c+v for c in "bcdfghjlmnpqrst" for v in "aeiou"]
def score(text):
    x = model.encode(lm.norm(text, "early", False))
    return model.score_idx(x)/(len(x)-3)

cipher = [t.rstrip("?") for line in (root/"transcription.txt").read_text().splitlines()
          for t in line.split()[1:] if not t.startswith("[")]
assert len(cipher) == 222
def read(tokens, table):
    return "".join(table.get(t, key.get(t, t)).strip("?!-") for t in tokens)

def check(tokens):
    scores = []
    for base in range(54,61):
        table = {str(base+i):u for i,u in enumerate(units)}
        scores.append((score(read(tokens,table)),base))
    print(sorted(scores,reverse=True))
    return max(scores)[1]

# Encode unrelated French with the same grid and single-letter signs.
# Literal fallback for missing letters, as their values are given to this test.
sample = ("Nous avons receu les lettres de vostre ambassadeur et nous luy avons "
          "fait entendre que nous desirons conserver la paix entre nos deux royaumes. "
          "Nous attendons de vos nouvelles par le retour de ce courrier et nous "
          "prions Dieu de vous avoir en sa sainte garde. Les deputez de la province "
          "sont venus ce matin a la cour et le conseil doit deliberer demain "
          "sur les propositions dont ils nous ont donne copie.")
sample = lm.norm(sample,"early",False)
rev = {v:k for k,v in key.items() if len(v)==1 and v!="-"}
control = []
while sample and len(control)<len(cipher):
    if sample[:2] in units:
        control.append(str(56+units.index(sample[:2])))
        sample = sample[2:]
    else:
        control.append(rev.get(sample[0], "!"+sample[0]))
        sample = sample[1:]
assert len(control)==len(cipher)
assert check(control)==56
assert check(cipher)==56
rng = random.Random(8703)
tokens = [t for t in key if t.isdigit() and 60<=int(t)<=128]
values = [key[t] for t in tokens]
observed = score(read(cipher,{}))
null = []
for _ in range(2000):
    rng.shuffle(values)
    null.append(score(read(cipher,dict(zip(tokens,values)))))
print("Observed, highest permutation, permutations >= observed:", observed,max(null),
      sum(x>=observed for x in null))
