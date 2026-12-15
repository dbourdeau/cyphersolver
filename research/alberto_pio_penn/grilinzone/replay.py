"""Project both stages of the Penn p. 341 alphabet onto p. 339."""
import csv
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DONOR = ROOT / "grilinzone_donor_frozen.tsv"
DONOR_HASH = "9544a4345e6df8332c34b979939d01b872773318184ae3395b5029e291da1566"


def project(signs, key):
    return "".join(" " if sign == " " else key.get(sign, "?") for sign in signs)


def main():
    if sha256(DONOR.read_bytes()).hexdigest() != DONOR_HASH:
        raise ValueError("Frozen donor table differs from the first transcription")
    with DONOR.open(encoding="utf-8") as rows:
        donor = {row["alias"]: row["value"] for row in csv.DictReader(rows, delimiter="\t")}
    donor["a"] = "u"  # Print a single historical u/v value in both projections.
    revised = {**donor, "p": "q", "R": "r", "f": "f", "v": "v"}
    with (ROOT / "target-signs.tsv").open(encoding="utf-8") as rows:
        for row in csv.DictReader(rows, delimiter="\t"):
            print(f'{row["line"]} donor    {project(row["signs"], donor)}')
            print(f'{row["line"]} revised  {project(row["signs"], revised)}')


if __name__ == "__main__":
    main()
