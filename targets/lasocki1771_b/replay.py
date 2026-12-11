"""Rebuild the frozen-key decryptions and expose both editions to docs/_replay.py."""

import csv
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "keys/system_B.tsv",
    "transcription": ["transcription_19.txt", "transcription_23.txt"],
    "reading": ["reading_19.md", "reading_23.md"],
}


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
        for dispatch in (19, 23)
        for (frame, first, last), text in edition(dispatch)
    }


def mechanical():
    key = frozen_key()
    for dispatch in (19, 23):
        pending = dict(cipher_rows(dispatch))
        for (frame, first, last), _ in edition(dispatch):
            units = [unit for row in range(first, last + 1) for unit in pending.pop((frame, row))]
            yield f"{frame}.{first:02}–{last:02}", [[(unit, key.get(unit)) for unit in units]]
        if pending:
            raise ValueError(f"No. {dispatch} has unaccounted cipher lines: {', '.join(map(str, pending))}")


def check_literal():
    """Compare every published value and joined string against the frozen table."""
    key = frozen_key()
    for dispatch in (19, 20, 21, 23):
        text = (HERE / f"decryption_{dispatch}.txt").read_text(encoding="utf-8")
        saved = re.findall(r"^(s\d+\.\d+) (.*)\n        (.*)$", text, re.M)
        expected = []
        for (frame, row), units in cipher_rows(dispatch):
            values = [key.get(unit, f"[{unit}]") for unit in units]
            expected.append((f"{frame}.{row:02}", " | ".join(values), "".join(values)))
        if saved != expected:
            raise ValueError(f"No. {dispatch} differs from the frozen-key output")
        print(f"No. {dispatch}: {len(saved)} lines of unedited key output reproduce")


if __name__ == "__main__":
    check_literal()
