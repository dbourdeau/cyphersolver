"""Reproduce the December 2026 word search against the specified Archive OCR files."""
import argparse
import csv
import hashlib
import re
from pathlib import Path
from urllib.request import urlopen


HERE = Path(__file__).resolve().parent
# The key is the received spelling. Count an alternative only once for that word.
APRIL = {
    word: {word} for word in
    "pavillion arrogance blameful gladsomely hygienic recommit stonig abitrate resemble demagogue suzarain conquer".split()
}
for received, alternative in [("pavillion", "pavilion"), ("abitrate", "arbitrate"),
                               ("suzarain", "suzerain"), ("stonig", "stoning")]:
    APRIL[received].add(alternative)

# The three overstruck or ambiguously divided January groups are outside this search.
LATER = set("""
    fibel lebaal rataplan dlouxeli tuboldnumd anzundet aptentured anomalidad anchora
    peluoe colligarem aseguraban teobroma resudino yantadors yacido yack verlanden
    dellbird tentant lepidoid yaccatres catchflys soothsayer dehesenlod sebabitis
    aptandi indable vymor cacolim barbipedas standgall ontplanken respergos yellowfish
    inculking cadialibus apricare desangra mamanplans regbarkeit rebosaren xinparx
    ydmloxo reprobirst gjplyjwd tubedi kanyxyamul xorusomtul wuotav desnuda stallion
    pyrr anziehen miniment tomalline kubel anomador aojolas spuktested torvisco tricon
    silviger gestern opvange
""".split())


def matches(data):
    words = set(re.findall(r"[a-z]+", data.decode("utf-8", errors="replace").lower()))
    april = sorted(word for word, alternatives in APRIL.items() if words & alternatives)
    return april, sorted(words & LATER)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory for identifier.txt OCR files")
    parser.add_argument("--fetch", action="store_true", help="download missing OCR from the Internet Archive")
    args = parser.parse_args()
    if args.fetch:
        args.directory.mkdir(parents=True, exist_ok=True)
    with (HERE / "screen_words.tsv").open() as source:
        scans = list(csv.DictReader(source, delimiter="\t"))
    for row in scans:
        identifier = row["identifier"]
        path = args.directory / (identifier + ".txt")
        if args.fetch and not path.exists():
            url = f"https://archive.org/download/{identifier}/{identifier}_djvu.txt"
            with urlopen(url, timeout=60) as response:
                data = response.read()
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise SystemExit(f"{identifier}: downloaded OCR differs from the recorded version")
            path.write_bytes(data)
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise SystemExit(f"{identifier}: OCR differs from the recorded version")
        april, later = matches(data)
        if (april, later) != (row["april"].strip("-").split(), row["later"].strip("-").split()):
            raise SystemExit(f"{identifier}: word lists disagree")
    print(f"{len(scans)} OCR files verified against {len(APRIL)} April and {len(LATER)} later word types.")
    for column in ("april", "later"):
        highest = max(len(row[column].strip("-").split()) for row in scans)
        print(f"{column}: {highest} matches in " + ", ".join(
            row["identifier"] for row in scans if len(row[column].strip("-").split()) == highest))


if __name__ == "__main__":
    main()
