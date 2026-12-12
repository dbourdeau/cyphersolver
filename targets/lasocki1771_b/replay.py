"""Replay the frozen System B table and check the literal files and validation pairs.

    python targets/lasocki1771_b/replay.py --check
    python docs/_replay.py lasocki1771_b --check
"""

import argparse
import csv
from itertools import groupby
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
TARGETS = (19, 23)
CRIBS = (20, 21)
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "keys/system_B.tsv",
    "transcription": ["transcription_19.txt", "transcription_23.txt"],
    "reading": ["reading_19.md", "reading_23.md"],
}
TARGET_HEADER = (
    "# Frozen System B replay\n"
    "# Each workshop line corresponds to one manuscript cipher line.\n"
    "# Vertical bars separate cipher groups. Brackets retain unread or unmapped figures.\n"
    "# Joined text preserves group content and makes no editorial restorations."
)
CRIB_HEADER = (
    "# Frozen System B replay of the crib ciphertext. The separate clear file is the period decipherment.\n"
    "# Vertical bars separate values. Brackets retain unread or unmapped figures."
)


def cipher_rows(dispatch):
    frame = None
    for raw in (HERE / f"transcription_{dispatch}.txt").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        scan = re.fullmatch(r"\[(s\d+)\]", raw)
        if scan:
            frame, row = scan[1], 0
            continue
        row += 1
        units = [unit for unit in raw.split() if unit != "/" and not unit.startswith("[")]
        yield (frame, row), units


def frozen_key():
    with (HERE / SOURCES["key"]).open(encoding="utf-8", newline="") as source:
        return {entry["code"]: entry["value"] for entry in csv.DictReader(source, delimiter="\t")}


def edition(dispatch):
    doc = (HERE / f"reading_{dispatch}.md").read_text(encoding="utf-8")
    for match in re.finditer(r"^### (s\d+)\.(\d+)–(\d+)\n(.*?)(?=^### |\Z)", doc, re.M | re.S):
        frame, first, last, text = match.groups()
        yield (frame, int(first), int(last)), text.strip()


def reading():
    # The upstream fold drops Polish ł. Transliterate it to l as declared in
    # the editions, and keep gap brackets around the checker's hole character.
    return {
        f"{frame}.{first:02}–{last:02}": re.sub(
            r"\[\.\.\.(?: \d+)?\]", "[#]", text.translate(str.maketrans("łŁ", "lL"))
        )
        for dispatch in TARGETS
        for (frame, first, last), text in edition(dispatch)
    }


def mechanical():
    key = frozen_key()
    for dispatch in TARGETS:
        pending = dict(cipher_rows(dispatch))
        for (frame, first, last), _ in edition(dispatch):
            units = [unit for row in range(first, last + 1) for unit in pending.pop((frame, row))]
            yield f"{frame}.{first:02}–{last:02}", [[(unit, key.get(unit)) for unit in units]]
        if pending:
            raise ValueError(f"No. {dispatch} has unaccounted cipher lines: {', '.join(map(str, pending))}")


def literal(dispatch, key):
    """Write both the group values and their unspaced join in manuscript order."""
    lines = [TARGET_HEADER if dispatch in TARGETS else CRIB_HEADER]
    for frame, rows in groupby(cipher_rows(dispatch), key=lambda item: item[0][0]):
        lines.extend(("", f"[{frame}]"))
        for (_, row), units in rows:
            values = [key.get(unit, f"[{unit}]") for unit in units]
            lines.append(f"{frame}.{row:02} " + " | ".join(values))
            lines.append("        " + "".join(values))
    if dispatch in TARGETS:
        lines.append("")
    return "\n".join(lines) + "\n"


def validation(key):
    """Emit one token/value pair per target body group."""
    header = (
        "# model: pl-1790\n"
        "# source: transcription_19.txt, transcription_23.txt and keys/system_B.tsv\n"
        "# note: Nos. 19 and 23 in manuscript order. ? marks an unread or unmapped group.\n"
    )
    rows = (
        f"{unit}\t{key.get(unit, '?')}\n"
        for dispatch in TARGETS
        for _, units in cipher_rows(dispatch)
        for unit in units
    )
    return header + "".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the recorded files")
    args = parser.parse_args()
    key = frozen_key()
    outputs = {
        f"decryption_{dispatch}.txt": literal(dispatch, key)
        for dispatch in sorted(TARGETS + CRIBS)
    }
    outputs["validation.tsv"] = validation(key)
    if {label for label, _ in mechanical()} != reading().keys():
        raise SystemExit("Cipher and reading labels differ")
    for name, result in outputs.items():
        path = HERE / name
        if args.check:
            if not path.is_file() or path.read_text(encoding="utf-8") != result:
                raise SystemExit(f"Replay differs from {name}")
        else:
            path.write_text(result, encoding="utf-8", newline="\n")
    print(f"{len(outputs) - 1} literal replays and validation.tsv "
          f"{'match' if args.check else 'written'}.")


if __name__ == "__main__":
    main()
