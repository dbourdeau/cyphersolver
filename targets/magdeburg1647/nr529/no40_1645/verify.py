"""Replay the published transcription of Werner No. 40 and check the eight sign slots."""
import csv
from pathlib import Path

target = Path(__file__).resolve().parents[2]
with (target / "key.tsv").open(encoding="utf-8") as source:
    key = {
        row["cipher"]: row["plain"]
        for row in csv.DictReader(
            (line for line in source if not line.startswith("#")), delimiter="\t"
        )
    }

def content(name):
    return [
        line for line in (target / name).read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]

original = content("transcriptions/f204_frame233_R3.txt")
expected = content("decryptions/f204_R3.txt")
decoded = [
    " ".join(
        "|" if word == "|" else "".join(key[char.lower()] for char in word)
        for word in line.split()
    )
    for line in original
]
assert len(original) == 7 and decoded == expected
assert [line.count("|") for line in decoded] == [0, 1, 0, 3, 2, 2, 0]
passage = " ".join(decoded)
for evidence in (
    "berichten auch | selbst",
    "consilia obhanden weren dasman lieber | die ertz undt stifter | | undtauch",
    "undtauch | zur recompens hingeben solte nur damit die | bey andern",
    "bleiben | aber | behal ten mochte",
):
    assert evidence in passage, evidence
print("Seven cipher lines, eight sign positions and four sequences reproduced.")
