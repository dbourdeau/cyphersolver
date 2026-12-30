"""Replay System B and check the literal files and validation pairs.

Nos. 19 and 23 use keys/system_B_v2.tsv, the cribs Nos. 20 and 21 the frozen keys/system_B.tsv.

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
POLYPHONY = {"222": ["ob", "miec"]}
SOURCES = {
    "key": "keys/system_B_v2.tsv",
    "transcription": ["transcription_19.txt", "transcription_23.txt"],
    "reading": ["reading_19.md", "reading_23.md"],
}
TARGET_HEADER = (
    "# System B replay, second table (keys/system_B_v2.tsv). Groups of 800 and above are nulls.\n"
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


def table(name):
    with (HERE / "keys" / name).open(encoding="utf-8", newline="") as source:
        return {entry["code"]: entry["value"].split("/")[0] for entry in csv.DictReader(source, delimiter="\t")}


def null(unit):
    return unit.isdigit() and int(unit) >= 800


def mechanical():
    key = table("system_B_v2.tsv")
    for dispatch in TARGETS:
        yield f"No. {dispatch}", [[(u, key.get(u)) for _, units in cipher_rows(dispatch) for u in units if not null(u)]]


def reading():
    out = {}
    for dispatch in TARGETS:
        text = (HERE / f"reading_{dispatch}.md").read_text(encoding="utf-8").split("## Text")[1].split("## End")[0]
        text = text.replace("*page break*", " ").translate(str.maketrans("łŁ{}", "lL[]"))
        words = []
        for word in re.findall(r"(?:\[[^\]]*\]|[^\s\[])+", text):
            inner = re.sub(r"[\[\]]", "", word)
            words.append(f"[{inner if re.search('[a-z]', inner, re.I) else '..'}]" if "[" in word else word)
        out[f"No. {dispatch}"] = " ".join(words)
    return out


def literal(dispatch, key):
    """Write both the group values and their unspaced join in manuscript order."""
    lines = [TARGET_HEADER if dispatch in TARGETS else CRIB_HEADER]
    for frame, rows in groupby(cipher_rows(dispatch), key=lambda item: item[0][0]):
        lines.extend(("", f"[{frame}]"))
        for (_, row), units in rows:
            values = ["·" if dispatch in TARGETS and null(unit) else key.get(unit, f"[{unit}]") for unit in units]
            lines.append(f"{frame}.{row:02} " + " | ".join(values))
            lines.append("        " + "".join(v for v in values if v != "·"))
    if dispatch in TARGETS:
        lines.append("")
    return "\n".join(lines) + "\n"


def validation(key):
    """Emit one token/value pair per target body group."""
    header = (
        "# model: pl-1790\n"
        "# source: transcription_19.txt, transcription_23.txt and keys/system_B_v2.tsv\n"
        "# note: Nos. 19 and 23 in manuscript order. ? marks an unread or unmapped group. Nulls (800 and above) are left out.\n"
    )
    rows = (
        f"{unit}\t{key.get(unit, '?')}\n"
        for dispatch in TARGETS
        for _, units in cipher_rows(dispatch)
        for unit in units if not null(unit)
    )
    return header + "".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the recorded files")
    args = parser.parse_args()
    key, frozen = table("system_B_v2.tsv"), table("system_B.tsv")
    outputs = {
        f"decryption_{dispatch}.txt": literal(dispatch, key if dispatch in TARGETS else frozen)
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
