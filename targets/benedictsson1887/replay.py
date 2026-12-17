"""Replay the sign transcription with a reading of the site's public key.

A sign token is one whitespace-separated token of signs.tsv that is not a grouping slash (/), a punctuation
token (. , ; =) or a clear word marked with !. Photographed nulls count as sign tokens. On that rule the upper
notice has 133 sign tokens and the lower 360; a plain split that keeps the punctuation gives 137 and 373."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    "key": "key-read.tsv",
    "transcription": "signs.tsv",
    "reading": "reading.tsv",
}


def read_table(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as table:
        return list(csv.DictReader(table, delimiter="\t"))


def units(token, key):
    if token in {".", ",", ";", "="}:
        return None, token
    if token.startswith("!"):
        return None, token[1:]
    if token.endswith("?"):
        return token, None
    value = key[token]
    return token, "" if value == "_" else value


def decoded_lines():
    key = {row["token"]: row["value"] for row in read_table(SOURCES["key"])}
    for row in read_table(SOURCES["transcription"]):
        yield row["line"], [
            [units(token, key) for token in group.split()]
            for group in row["signs"].split("/")
        ]


def mechanical():
    # Word boundaries in signs.tsv constrain the comparison across holes.
    for line, words in decoded_lines():
        for number, word in enumerate(words, start=1):
            if any(unit is not None for unit, _ in word):
                yield f"{line}.{number:02}", [word]


def reading():
    return {
        f"{row['line']}.{number:02}": word
        for row in read_table(SOURCES["reading"])
        for number, word in enumerate(row["reading"].split(), start=1)
        if not word.isdecimal()
    }


def main():
    for line, words in decoded_lines():
        decoded = ("".join(value if value is not None else "?" for _, value in word)
                   for word in words)
        print(f"{line}\t{' '.join(decoded)}")


if __name__ == "__main__":
    main()
