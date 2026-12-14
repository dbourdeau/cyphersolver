"""Search the verse lines in a local POSTDATA Poeti d'Italia source tarball."""

import argparse
import json
import re
import tarfile
from collections import Counter

PHRASES = (
    "altisono similis",
    "credit regnare",
    "fallitur in sociis",
    "confert depellere talem",
    "altisono",
    "vellera tincta",
)


def normalize(text):
    text = text.lower().translate(str.maketrans({"j": "i", "v": "u", "æ": "ae"}))
    return " ".join(re.findall("[a-z]+", text))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="Path to a downloaded .tar.gz archive")
    archive = parser.parse_args().archive
    patterns = {phrase: f" {normalize(phrase)} " for phrase in PHRASES}
    matches = Counter()
    files = lines = 0
    with tarfile.open(archive, "r:gz") as corpus:
        for entry in corpus:
            if not (entry.isfile() and "/json/" in entry.name and entry.name.endswith(".json")):
                continue
            files += 1
            with corpus.extractfile(entry) as stream:
                work = json.load(stream)
            for section in work["text"]:
                for verse in section:
                    lines += 1
                    text = f" {normalize(verse['verse'])} "
                    for phrase, pattern in patterns.items():
                        if pattern in text:
                            matches[phrase] += 1
    print(f"{files} files, {lines} verse entries")
    for phrase in PHRASES:
        print(f"{phrase}: {matches[phrase]}")


if __name__ == "__main__":
    main()
