"""Decode a complete frame and check the diplomatic reading word by word."""
import argparse
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))
from decrypt import dec_word, load_key, tokens
from reading import check_unit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frame", choices=("24874", "24876"), default="24874", nargs="?")
    frame = parser.parse_args().frame
    line_count = {"24874": 20, "24876": 10}[frame]
    key = load_key(ROOT / "key_frozen.tsv")
    with (HERE / f"frame-{frame}.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    if [r["line"] for r in rows] != [f"L{i:02d}" for i in range(1, line_count + 1)]:
        raise ValueError("Expected one row per cipher line, in manuscript order")

    clear = {"<SA>": "S.A.", "<VE>": "V.E."}
    words = []
    sign_count = 0
    pending = ""
    pending_signs = ""
    for row in rows:
        signs, marked = row["signs"].split(), row["marked"].split()
        decoded = []
        for i, (group, unit) in enumerate(zip(signs, marked, strict=True)):
            if group in clear:
                expected = clear[group]
                if unit != expected or pending:
                    raise ValueError("Unexpected clear abbreviation")
                decoded.append(f"<{expected}>")
                continue
            value = dec_word(group, key)
            part = unit.removesuffix("=")
            if not check_unit(part, value)[0]:
                raise ValueError(f"{row['line']} {group} gives {value}, incompatible with {unit}")
            sign_count += len(tokens(group))
            decoded.append(value)
            if unit == "-":
                if pending:
                    raise ValueError("Unexpected null group inside a divided word")
                continue
            pending += part
            pending_signs += group
            if unit.endswith("="):
                if i != len(signs) - 1:
                    raise ValueError("A divided word must reach the line end")
            else:
                words.append((pending, pending_signs))
                pending = ""
                pending_signs = ""
        print(row["line"], " ".join(decoded), sep="\t")
    if pending:
        raise ValueError("Unfinished word at the end of the frame")
    repaired = sum("{" in word for word, _ in words)
    unambiguous = sum(
        "{" not in word and not any(char in signs for char in "SG?")
        for word, signs in words
    )
    print(f"{sign_count} signs, {len(words)} cipher words, {repaired} with explicit repairs, "
          f"{unambiguous} without repairs or S/G/? in the sign copy", file=sys.stderr)


if __name__ == "__main__":
    main()
