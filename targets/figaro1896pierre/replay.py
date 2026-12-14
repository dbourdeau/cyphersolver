"""Replay the Pierre notice (7224) with the published vowel substitution."""
import csv
import string
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
SOURCES = dict(key="key.tsv", transcription="transcription.txt", reading="reading.txt")


def text(name):
    return (HERE / name).read_text(encoding="utf-8").strip()


KEY = {row["cipher"]: row["plaintext"].split("/")
       for row in csv.DictReader(text("key.tsv").splitlines(), delimiter="\t")}
POLYPHONY = {c: values[1:] for c, values in KEY.items() if len(values) > 1}


def printed_lines():
    head, body = text("transcription.txt").split(" ", 1)
    if head != "PIERRE.":
        raise ValueError("Expected the clear heading PIERRE.")
    return body.lower().removesuffix(".").splitlines()


def mechanical():
    return [("7224", [[(c, KEY[c][0]) for c in word if c != "'"]
                      for line in printed_lines() for word in line.split()])]


def reading():
    return {"7224": text("reading.txt")}


def main():
    # Check the inverse table, including every consonant that can stand for itself.
    encode = str.maketrans("aeiou", "bfkpx")
    letters = string.ascii_lowercase
    lines = printed_lines()
    signs = set("".join(lines)) - {" ", "'"}
    if KEY != {c: [p for p in letters if p.translate(encode) == c] for c in signs}:
        raise ValueError("Key table disagrees with the published rule")
    # Keep the apostrophe and the two printed groups for rendez-vous.
    plain = unicodedata.normalize("NFD", reading()["7224"].lower())
    plain = "".join(c for c in plain if not unicodedata.combining(c))
    words = plain.replace("’", "'").replace("-", " ").replace(",", "").replace(".", "").split()
    if " ".join(words).translate(encode) != " ".join(lines):
        raise ValueError("Reading does not reproduce the print")
    display = {c: values[0] if len(values) == 1 else "{" + "/".join(values) + "}"
               for c, values in KEY.items()}
    display["'"] = "'"
    rows = ["line\tcipher\tpossible_plaintext\treading"]
    pairs = ["# model: fr-modern", "# source: transcription.txt and reading.txt via replay.py"]
    for number, line in enumerate(lines, 1):
        for word in line.split():
            chosen = words.pop(0)
            choices = "".join(display[c] for c in word)
            rows.append(f"{number}\t{word}\t{choices}\t{chosen}")
            pairs.extend(f"{c}\t{p}" for c, p in zip(word, chosen) if c != "'")
    for name, rows_out in [("decryption.tsv", rows), ("validation.tsv", pairs)]:
        if text(name) != "\n".join(rows_out):
            raise ValueError(f"Mismatch in {name}")
    print(f"{len(rows)-1} printed groups, {len(pairs)-2} letters, all reproduced.")


if __name__ == "__main__":
    main()
