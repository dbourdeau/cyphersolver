"""Enumerate nearby historical key entries. Pass one or more newline-delimited word lists."""
import csv
from itertools import combinations
from pathlib import Path
import sys

key = Path(__file__).resolve().parents[2] / "key/codebook_M97_13_transcription.csv"
lists = sys.argv[1:] or ["/usr/share/dict/american-english", "/usr/share/dict/british-english"]
words = {word.lower() for path in lists for word in Path(path).read_text().splitlines()}


def nearby(written, candidate):
    return len(written) == len(candidate) and sum(a != b for a, b in zip(written, candidate)) <= 1


with key.open() as stream:
    for row in csv.DictReader(stream):
        number = row["morris_number_after_reversal"]
        value = row["reading"].lower()
        if nearby("575", number):
            for removed in combinations(range(len(value)), 2):
                stem = "".join(c for i, c in enumerate(value) if i not in removed)
                word = stem + "tiously"
                if word in words:
                    print("575", number, value, word)
        for written in ("1150", "1151", "1153"):
            if nearby(written, number):
                for ending in sorted({value, value.replace("v", "u")}):
                    word = "act" + ending
                    if word in words:
                        print(written, number, value, word)
