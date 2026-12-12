"""Extract dated cipher and decipherment pairings from specified Florence inventory pages."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys

DIGEST = "361858e097e8169dc30ba1530a1eadbb665180d4af23f7d5bbc1c5aac2d7c838"
ENTRY = re.compile(
    r"^(\d+)\. (Galeotto dei Medici|Bernardino Castellari(?:o \(Castellari\))?)"
    r"[^\d]{0,75}(\d+)\s+(Roma|Zurigo), (\d+) (aprile|maggio) 1522, cc\. (\d+-\d+)", re.M)
NOTE = re.compile(
    r"^(\d+)\s+La lettera è (in cifra|in parte cifrata)[;,]\s+"
    r"(?:a c\.|alle cc\.) (\d+(?:-\d+)?)\s+vi è la\s+relativa\s+decifrazione", re.M)


def extract(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the 2025 Responsive III* PDF cited in NOTES.md")
    for number in (431, 455, 456, 457, 458, 459):
        text = subprocess.check_output(["pdftotext", "-raw", "-f", str(number),
                                        "-l", str(number), str(path), "-"], encoding="utf8")
        text = re.sub(r"(?<=[a-z])-\n(?=[a-z])", "", text)
        notes = {n: (kind, clear) for n, kind, clear in NOTE.findall(text)}
        for item, name, n, place, day, month, cipher in ENTRY.findall(text):
            if n in notes:
                kind, clear = notes[n]
                date = f"1522-{'04' if month == 'aprile' else '05'}-{int(day):02}"
                yield (date, place, name, 22 if number == 431 else 25, int(item),
                       cipher, clear, kind, number, n)


if __name__ == "__main__":
    pairs = sorted(extract(Path(sys.argv[1])))
    assert len(pairs) == 13
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow("date place sender filza item dispatch decipherment extent pdf_page note".split())
    writer.writerows(pairs)
