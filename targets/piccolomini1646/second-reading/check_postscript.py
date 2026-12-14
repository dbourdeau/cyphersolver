"""Replay the later reading and check inclusion of the earlier excerpt."""
import csv
import hashlib
import sys

from check_frame import HERE, ROOT, check_unit, dec_word, load_key, tokens


def main():
    if len(sys.argv) == 2:
        with open(sys.argv[1], "rb") as photo:
            if hashlib.sha256(photo.read()).hexdigest() != (
                "ed51469c68c0a8cbe8893367e364000711cbe70f5400d3f6fc393136953c39c9"
            ):
                raise ValueError("Expected the original 24873_2.jpg")
    key = load_key(ROOT / "key_frozen.tsv")
    excerpt = {}
    with (ROOT / "heldout_24873_2_transcription.txt").open(encoding="utf-8") as source:
        for line in source:
            if line.startswith("L"):
                label, *groups = line.split()
                excerpt[label] = groups
    with (HERE / "postscript-24873_2.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    if [r["line"] for r in rows] != [f"L{i:02d}" for i in range(1, 7)]:
        raise ValueError("Expected six lines in sequence")
    for row in rows:
        label = row["line"]
        groups = row["signs"].split()
        stream = "".join(tokens("".join(groups)))
        for old in excerpt.get(label, []):
            if old != "[...]":
                _, found, stream = stream.partition(old)
                if not found:
                    raise ValueError(f"{label} missing earlier group {old}")
        values = [dec_word(g, key) for g in groups]
        for unit, value in zip(row["marked"].split(), values, strict=True):
            if not check_unit(unit, value)[0]:
                raise ValueError(f"{label} {value} incompatible with {unit}")
        print(label, " ".join(values), sep="\t")


if __name__ == "__main__":
    main()
