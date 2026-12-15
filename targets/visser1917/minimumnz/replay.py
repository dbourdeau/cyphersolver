"""Apply the proposed strip values and compare the archived blind v3 classes."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent


def rows(filename):
    with (HERE / filename).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    key = {r["sign"]: r["value"] for r in rows("key.tsv")}
    assert len(key) == len(set(key.values())) == len(rows("key.tsv"))
    old = next((HERE.parent / "houtrouw2026/blind_readings").glob("*v3*.md")).read_text()
    prior = dict(re.findall(r"^(L[1-8])  (.*)$", old, re.M))
    source = (HERE / "transcription.txt").read_text().splitlines()
    assert len(source) == len(prior) == 8
    mapped = ["position\tline\tframe39_x\tv3\tproposed\tvalue"]
    literal, classes, signs = [], [], []
    for number, line in enumerate(source, 1):
        label, *tokens = line.split()
        assert label == f"L{number}"
        # Angles and slashes in a single H are one sign as in the v3 segmentation.
        old_cells = prior[label].split(" | ")
        if number == 5:
            old_cells.append("790 #?")
        text = ""
        for token, cell in zip(tokens, old_cells, strict=True):
            x, family, *_ = cell.split()
            if token.lstrip("?") == "-":
                assert family.startswith("-")
                text += "-"
                continue
            family = family.rstrip('?"')
            assert family != "-"
            value = key[token.lstrip("?")]
            text += value
            signs.append(token)
            classes.append(family)
            mapped.append(f"{len(signs)}\t{label}\t{x}\t{cell[len(x)+1:]}\t{token}\t{value}")
        literal.append(label + " " + text)
    words = rows("words.tsv")
    stream = "".join(key[s.lstrip("?")] for s in signs)
    assert set(stream) == set(key.values())
    end = 0
    totals = Counter()
    reading = (HERE / "reading_es.txt").read_text(encoding="utf-8")
    tokens = re.findall(r"\[\?[^\]]+\]|\w+", reading)
    for row, word in zip(words, tokens, strict=True):
        assert word.startswith("[?") == (row["status"] == "trial")
        if row["status"] == "read":
            plain = unicodedata.normalize("NFD", word.upper())
            assert "".join(c for c in plain if not unicodedata.combining(c)) == row["literal"]
        start = int(row["first"]) - 1
        assert start == end
        end = int(row["last"])
        assert stream[start:end] == row["literal"]
        assert row["status"] in ("trial", "read")
        totals[row["status"]] += 1
        totals[row["status"] + "_signs"] += end - start
    assert end == len(stream)
    for name, lines in (("positions.tsv", mapped), ("decryption.txt", literal)):
        result = "\n".join(lines) + "\n"
        if "--write" in sys.argv:
            (HERE / name).write_text(result, encoding="utf-8")
        assert result == (HERE / name).read_text(encoding="utf-8")
    print(len(signs), "signs,", len(key), "classes,", sum(t.startswith("?") for t in signs),
          "doubtful sign readings", totals)
    # Best possible score for these proposed letters with one value per v3 label.
    # Ignore the two unread positions and the extra edge sign. No injectivity required.
    votes = defaultdict(Counter)
    for code, letter in zip(classes, stream, strict=True):
        if code != "#":
            votes[code][letter] += 1
    for code, counts in sorted(votes.items()):
        if len(counts) > 1:
            print(code, dict(counts))
    # Drop a line and assign each old class the unique plurality on the others.
    # This is a retrospective compatibility check with the proposed text.
    correct = assigned = 0
    for line in prior:
        training = defaultdict(Counter)
        pairs = list(zip(classes, stream, (r.split("\t")[1] for r in mapped[1:]), strict=True))
        for code, letter, row in pairs:
            if row != line and code != "#":
                training[code][letter] += 1
        out = ""
        for code, letter, row in pairs:
            if row != line:
                continue
            ranked = training[code].most_common()
            guess = "?"
            if ranked and (len(ranked) == 1 or ranked[0][1] > ranked[1][1]):
                guess = ranked[0][0]
            assigned += guess != "?"
            correct += guess == letter
            out += guess
        print(line, out)
    print("v3 cross-line agreement", correct, "of", assigned, "assigned")
    print("v3 agreement ceiling", sum(max(c.values()) for c in votes.values()),
          "/", sum(sum(c.values()) for c in votes.values()))


if __name__ == "__main__":
    main()
