"""Replay the existing R3 transcription of the May 1646 No. 22 diary annex."""
import csv
from pathlib import Path

target = Path(__file__).resolve().parents[2]
keyfile = target / "key.tsv"
with keyfile.open(encoding="utf-8") as stream:
    key = {
        row["cipher"]: row["plain"]
        for row in csv.DictReader(
            (line for line in stream if not line.startswith("#")), delimiter="\t"
        )
    }

def lines(path):
    return [
        line for line in (target / path).read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]

transcription = lines("transcriptions/f104_frame121_R3.txt")
decoded = [
    " ".join(
        "|" if word == "|" else "".join(key.get(c.lower(), "?") for c in word)
        for word in line.split()
    )
    for line in transcription
]
assert len(decoded) == 16
assert decoded == lines("decryptions/f104_R3.txt")
phrases = [
    (0, 4, "die uier streiligen undt uermeinte min dischte lehnstucken"),
    (4, 14, "addies uirae uerbleiben solte"),
    (4, 14, "nach schweden abgeoangnen relation gerade dasoontrarium berichtet"),
    (4, 14, "post repulsam pro declinalra sua alisque ooncilianda inuidia"),
    (14, 16, "aneinem munsterischen burger"),
]
for start, end, phrase in phrases:
    assert phrase in " ".join(decoded[start:end]), phrase
print("Reproduced sixteen R3 lines and five anchors across all three entries.")
