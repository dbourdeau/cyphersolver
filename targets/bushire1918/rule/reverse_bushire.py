"""Reverse the uninterrupted group stream without inventing word boundaries."""

import argparse
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transcript", type=Path,
                        help="Whitespace-separated A–Z or ? groups in wire order")
    args = parser.parse_args()

    groups = args.transcript.read_text(encoding="utf-8").upper().split()
    if not groups or any(not re.fullmatch(r"[A-Z?]+", group) for group in groups):
        parser.error("Expected A–Z or ? group characters and whitespace.")
    print("".join(groups)[::-1])


if __name__ == "__main__":
    main()
