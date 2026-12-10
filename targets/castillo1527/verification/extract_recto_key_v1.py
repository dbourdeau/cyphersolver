"""Write the key from the last best-so-far line of the frozen recto-only trial."""
import csv
from pathlib import Path
import sys


def extract(recto, log):
    with recto.open(encoding="utf-8") as source:
        signs = [
            sign.lstrip("?")
            for row in csv.DictReader(source, delimiter="\t")
            for sign in row["signs"].split()
        ]
    restart, score, accuracy, text = log.read_text().splitlines()[-1].split()
    if accuracy != "None":
        raise ValueError("Expected output of a real-cipher trial")
    key = {}
    for sign, letter in zip(signs, text, strict=True):
        if key.setdefault(sign, letter) != letter:
            raise ValueError(f"Inconsistent recto value for {sign}")
    print(f"# Recto-only fit, best restart {restart}, training score {score}")
    for sign, letter in key.items():
        print(f"{sign}\t{letter}")


if __name__ == "__main__":
    extract(Path(__file__).with_name("recto_v1.tsv"), Path(sys.argv[1]))
