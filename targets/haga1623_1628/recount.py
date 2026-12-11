"""Recount the physical-line word tokens in the Haga reading files."""
from collections import Counter
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ENCLOSURES_OUTSIDE_CATALOGUE = {
    "4543_unit2_sample_reading.txt",
    "4544_27nov_partial_reading.txt",
}
# An unresolved span can contain restoration brackets indicating a physical loss.
MARKS = re.compile(r"‹[^›]*›|\{[^}]*\}|\[[^\]]*\]|\(\d+\?\)", re.DOTALL)


def count_words(path):
    lines = [line for line in path.read_text().splitlines() if not line.startswith("#")]
    text = "\n".join(lines)
    marks = list(MARKS.finditer(text))
    counts = Counter()
    for token in re.finditer(r"\S+", text):
        if not re.search(r"[\w?‹]", token.group()):
            continue
        kind = "certain"
        for mark in marks:
            if mark.start() < token.end() and token.start() < mark.end():
                kind = {"‹": "unresolved", "[": "restored"}.get(mark.group()[0], "probable")
                break
        counts[kind] += 1
    return counts


def main():
    texts = json.loads((HERE / "profile.json").read_text())["outcome"]["texts"]
    catalogue = Counter()
    all_blocks = Counter()
    for block in texts:
        name = block["reading"]
        counts = count_words(HERE / name)
        total = sum(counts.values())
        print(f"{name}: {counts['certain']}/{total}")
        if (total, total - counts["certain"]) != (block["cipher_words"], block["holes"]):
            raise SystemExit(f"{name}: count differs from profile.json")
        all_blocks.update(counts)
        if name not in ENCLOSURES_OUTSIDE_CATALOGUE:
            catalogue.update(counts)
    for name, counts in (("Catalogue", catalogue), ("All blocks", all_blocks)):
        print(f"{name}: {counts['certain']}/{sum(counts.values())} certain, "
              f"{counts['probable']} probable, {counts['restored']} restored, "
              f"{counts['unresolved']} unresolved")


if __name__ == "__main__":
    main()
