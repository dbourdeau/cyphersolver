"""Reproduce every fixed-order sliding deletion and both literal-length scores."""
from array import array
import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from replay import EVIDENCE, inputs, project

key, rank, hand, typed, layouts = inputs()
table = array("f")
with Path(sys.argv[1]).open("rb") as model:
    table.fromfile(model, 27 ** 4)


def score(text):
    state = 27 ** 3 - 1
    total = 0.0
    for letter in text:
        state = state * 27 + (26 if letter == "?" else ord(letter) - 65)
        total += table[state]
        state %= 27 ** 3
    return total / len(text)


observed = []
for i in range(len(hand) - 4):
    text, _ = project(hand[:i] + hand[i + 5:], rank)
    observed.append((score(text), i + 1, hand[i:i + 5], text))
with (EVIDENCE / "sliding-deletions.tsv").open(newline="") as source:
    saved = [(float(value), int(pos), token, text) for value, pos, token, text in csv.reader(source, delimiter="\t")]
assert sorted(observed, reverse=True) == saved
assert len({record[3] for record in saved}) == 236
assert [(p, token) for value, p, token, _ in saved if value == saved[0][0]] == [
    (213, "QNTOL"), (212, "LQNTO"), (211, "OLQNT"),
]
scores = {name: score(project(tape, rank)[0]) for name, (tape, _) in layouts.items()}
assert round(scores["typescript"], 6) == 0.853710
assert round(scores["manuscript_primary"], 6) == 1.148927
assert round(score(project(hand, rank)[0]), 6) == -0.421639
print("250 sliding deletions reproduced; 236 distinct, starts 211–213 tied.")
for name, tape in (("manuscript_full", hand), ("typescript_full", typed)):
    literal = project(tape, rank)[0]
    anchors = ("TRIDVA", "OSOBYIOTDEL", "DVOETOCHIE", "STANCIINA", "NOMEROV",
               "RASPREDELITELQ", "KONTROLQNOI", "KOMUTATOR")
    assert not any(anchor in literal for anchor in anchors)
    print(f"{name}: {score(literal):.6f}, zero of eight literal anchors")
for name, value in scores.items():
    print(f"{name}: {value:.6f}")
