"""Apply frozen March values to five fixed June cipher spans."""
import argparse
import csv
import json
import random
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tsv(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.reader(source, delimiter="\t"))


def load_key(key_directory):
    key = dict(tsv(key_directory / "march_alphabet.tsv"))
    for base, *row in tsv(key_directory / "march_rows.tsv"):
        for digit, value in enumerate(row, start=2):
            if value != "-":
                key[f"{base}{digit}"] = value
    return key


def normalized(text):
    text = unicodedata.normalize("NFD", text.casefold())
    return "".join(symbol for symbol in text if symbol.isalpha() or symbol == "?")


def similarity(actual, expected):
    scores = list(range(len(expected) + 1))
    for j, actual_letter in enumerate(actual, 1):
        previous, scores = scores, [j]
        for i, expected_letter in enumerate(expected, 1):
            scores.append(min(scores[-1] + 1, previous[i] + 1,
                              previous[i - 1] + (actual_letter != expected_letter)))
    edits = scores[-1]
    return 1 - edits / max(len(actual), len(expected)), edits


def replay(key, tokens):
    return "".join(key.get(token, "?") for token in tokens)


def left_sum(values):
    # Preserve the original order of floating point additions on Python 3.12+.
    total = 0.0
    for value in values:
        total += value
    return total


def score(key, row, rng):
    name, location, witness, raw_glyphs, raw_reference = row
    glyphs = raw_glyphs.split()
    selected = list(dict.fromkeys(glyph for glyph in glyphs if glyph in key))
    values = [key[glyph] for glyph in selected]
    raw_reading = replay(key, glyphs)
    reference = normalized(raw_reference)
    observed, edits = similarity(normalized(raw_reading), reference)
    null = []
    for _ in range(1000):
        rng.shuffle(values)
        trial = replay(dict(zip(selected, values)), glyphs)
        null.append(similarity(normalized(trial), reference)[0])
    return {
        "name": name, "cipher": location, "witness": witness,
        "groups": len(glyphs),
        "mapped": sum(glyph in key for glyph in glyphs),
        "reading": raw_reading, "reference": raw_reference, "edits": edits,
        "similarity": observed, "null_best": max(null), "null_mean": left_sum(null) / len(null),
        "null_at_least_observed": sum(value >= observed for value in null),
        "passes": observed >= 0.75 and observed > max(null),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key_directory", type=Path, help="Directory with local March chart transcriptions")
    parser.add_argument("--check", action="store_true", help="Compare with the saved results")
    options = parser.parse_args()
    key = load_key(options.key_directory)
    for label in ("initial", "hook"):
        rng = random.Random(20261212)
        rows = tsv(ROOT / f"samples_{label}.tsv")[1:]
        results = [score(key, row, rng) for row in rows]
        if options.check:
            expected = json.loads((ROOT / f"results_{label}.json").read_text(encoding="utf-8"))
            if results != expected:
                raise SystemExit(f"{label} sample results differ")
        print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
