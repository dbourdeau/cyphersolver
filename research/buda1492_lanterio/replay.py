"""Replay the Buda readings against the published Bakócz alphabet. Uses only the standard library."""
import json
from pathlib import Path

KEY = Path(__file__).resolve().parents[2] / "targets" / "buda1490" / "key.json"

# Labels follow targets/buda1490/transcription/signs.md. A question mark is a
# glyph whose 1490 label remains uncertain. Each source row is a human transcription.
PASSAGES = [
    ("2809 recto, first cipher line", "D w qA o a w x L j w N", "meseremafeo"),
    ("2809 verso, first address line", "Y o qB w a ? 3 5 N d gA D 4 3 gA", "reuer?ndodomino"),
    ("2809 verso, address line 2 opening", "D L j o U", "mafeo"),
    ("2809 verso, address line 2 through first two signs of line 3",
     "Q Y 2 M 4 z hA 4 w 3", "triuillien"),
    ("2808 verso, address line 1 after the leading sign", "a o M w Y o 3 5 gA", "reuerendo"),
    ("2808 verso, address line 2 opening", "5 N D 4 P U", "domino"),
    ("2808 verso, address line 3 through first sign of line 4",
     "Q Y 4 ooA 2 z hA 4 w 3 qA m", "triuilliensi"),
]

def main():
    alphabet = json.loads(KEY.read_text(encoding="utf-8"))
    for location, labels, expected in PASSAGES:
        options = []
        for label in labels.split():
            values = ["?"] if label == "?" else alphabet[label]["values"]
            options.append(values)
        reading = "".join(values[0] for values in options)
        print(location)
        print(f"  labels  {labels}")
        print("  values  " + " ".join("/".join(values) for values in options))
        print(f"  first   {reading}")
        if reading != expected:
            raise SystemExit(f"Unexpected reading at {location}: {reading!r} (expected {expected!r})")

if __name__ == "__main__":
    main()
