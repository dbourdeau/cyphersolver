"""Check the 1905 control and print the two later cards using its published key."""

import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # the Paso Robles sign-off has a triangle
KEYED_KINDS = {"cipher", "interlinear", "signoff"}


def main():
    target = HERE.parent
    with (target / "key.json").open(encoding="utf-8") as source:
        table = str.maketrans(json.load(source)["key"])
    old_cipher = (target / "transcription.txt").read_text(encoding="utf-8")
    old_decryption = (target / "decryption.txt").read_text(encoding="utf-8")
    if old_cipher.translate(table) != old_decryption:
        raise ValueError("The published key failed to reproduce the 1905 control")

    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow(["witness", "line", "kind", "alternative_key_output", "key_output"])
    with (HERE / "transcriptions.tsv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            primary = row["cipher_or_clear"]
            alternative = row["alternative_cipher"]
            if row["kind"] in KEYED_KINDS:
                primary = primary.translate(table)
                alternative = alternative.translate(table)
            output.writerow([row["witness"], row["line"], row["kind"], alternative, primary])


if __name__ == "__main__":
    main()
