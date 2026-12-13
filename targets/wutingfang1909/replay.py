"""Replay the four-digit public Chinese telegraph code in the Washington cable."""
import argparse
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent

def replay():
    rows = [
        line.split()
        for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    ]
    if len(rows) != 4 or any(len(row) != 4 for row in rows):
        raise ValueError("Expected four rows of four transport groups.")
    if any(re.fullmatch(r"[0-9]{5}", group) is None for row in rows for group in row):
        raise ValueError("Transport groups must have five digits.")
    stream = "".join(group for row in rows for group in row)
    if stream[-4:] != "0000":
        raise ValueError("Expected four terminal padding zeroes.")
    codes = [stream[i:i + 4] for i in range(0, len(stream) - 4, 4)]
    with (HERE / "key.tsv").open(encoding="utf-8") as handle:
        data = csv.DictReader((line for line in handle if not line.startswith("#")), delimiter="\t")
        key = {row["code"]: row["character"] for row in data}
    return codes, [key[code] for code in codes]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    codes, characters = replay()
    plaintext = "".join(characters)
    ledger = "position\tcode\tcharacter\n" + "".join(
        f"{position}\t{code}\t{character}\n"
        for position, (code, character) in enumerate(zip(codes, characters), 1)
    )
    if options.check:
        expected = (HERE / "decryption.txt").read_text(encoding="utf-8").strip()
        reading = (HERE / "reading.md").read_text(encoding="utf-8")
        published = "".join(re.findall(r"[㐀-鿿]", reading))
        if plaintext != expected or plaintext != published:
            raise SystemExit("Replay differs from the published text.")
        if ledger != (HERE / "groups.tsv").read_text(encoding="utf-8"):
            raise SystemExit("Replay differs from the group ledger.")
        print(f"{len(characters)} characters exact, 4 padding digits excluded.")
    else:
        print(ledger, end="")

if __name__ == "__main__":
    main()
