"""Reproduce the text and validation pairs for ASF MdP 425, 9 April 1554."""
from collections import defaultdict
from functools import cache
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from decoder import decode, load_key, text_of

DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key_B.txt", "transcription": "transcription.txt", "reading": "decryption.txt"}


@cache
def decipher():
    transcriptions = defaultdict(list)
    for row in (ROOT / SOURCES["transcription"]).read_text(encoding="utf-8").splitlines():
        if row and not row.startswith("#"):
            label, figures = row.split()
            transcriptions[label.partition(":")[0]].append((label, figures))
    key = load_key(ROOT / SOURCES["key"])
    return [row for lines in transcriptions.values() for row in decode(lines, key)[0]]


def mechanical():
    return [(label, [[unit] for unit in units]) for label, units in decipher()]


def reading():
    # The line-level replay checks the literal decode. The Italian edition is separate.
    rows = {}
    for line in (ROOT / SOURCES["reading"]).read_text(encoding="utf-8").splitlines():
        label, literal = line.split(" ", 1)
        rows[label] = re.sub(r"\[[?0-9]+\]", "[…]", literal)
    return rows


def generated():
    key = load_key(ROOT / SOURCES["key"])
    decryption = []
    qualified = []
    pairs = ["# model: it-cinquecento", "# source: all five cipher-bearing folios, segmented with key B"]
    counts = defaultdict(lambda: [0, 0, 0, 0])
    for label, units in decipher():
        decryption.append(f"{label} {text_of(units)}")
        tokens = []
        folio = label.partition(":")[0]
        counts[folio][0] += len(units)
        for code, value in units:
            counts[folio][1] += len(code)
            counts[folio][2] += len(code) if value is not None else 0
            counts[folio][3] += value is None
            uncertain = "|" in key.get(code, "") or code in {"03", "81"}
            if value is None:
                tokens.append(f"[{code}]")
            elif uncertain:
                tokens.append(f"[{value}]")
            elif value != "-":
                tokens.append(value)
            # The validator needs one value per type. Keep selected values as distinct
            # labels, with no claim that the mark distinguishing them has been read.
            variant = f"{code}={value}" if "|" in key.get(code, "") else code
            pairs.append(f"{variant}\t{value if value is not None else '?'}")
        qualified.append(f"{label} {' '.join(tokens)}")
    return {
        "decryption.txt": "\n".join(decryption) + "\n",
        "qualified_units.txt": "\n".join(qualified) + "\n",
        "validation.tsv": "\n".join(pairs) + "\n",
    }, counts


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    files, counts = generated()
    for name, expected in files.items():
        p = ROOT / name
        if args.write:
            p.write_text(expected, encoding="utf-8")
        elif p.read_text(encoding="utf-8") != expected:
            parser.exit(1, f"{name} differs from the decoder output\n")
    for folio, (units, figures, assigned, holes) in counts.items():
        print(f"{folio}: {units} units, {assigned}/{figures} figures assigned, {holes} unvalued units")


if __name__ == "__main__":
    main()
