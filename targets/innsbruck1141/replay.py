"""Replay the seven collated lines at word and sign level."""
import argparse
from csv import DictReader
from itertools import groupby
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "cipher.txt", "reading": "reading.md",
           "alignment": "evidence/COLLATION.tsv"}


def contents(name):
    return (BASE / name).read_text(encoding="utf-8")


def table(name):
    with (BASE / name).open(encoding="utf-8", newline="") as file:
        return list(DictReader(file, delimiter="\t"))


def key():
    return {
        (r["system"], r["glyph"]): (r["value"] if r["status"] == "attested" else None)
        for r in table(SOURCES["key"])
    }


def words():
    rows = table(SOURCES["alignment"])
    lines = []
    for _, group in groupby(rows, key=lambda row: row["row"]):
        line = list(group)
        assert [int(row["slot"]) for row in line] == list(range(1, len(line) + 1))
        lines.append(" ".join(row["source"] for row in line))
    assert lines == contents(SOURCES["transcription"]).splitlines()
    return rows


def word_label(row):
    return row["row"] + "." + row["slot"]


def signs(row):
    pattern = r"p[1-5?]|." if row["system"] == "barred" else r"."
    return re.findall(pattern, row["source"])


def decode_word(row, lookup):
    system = row["system"]
    keep = {int(n) for n in row["retain"].split(",") if n}
    for i, sign in enumerate(signs(row), 1):
        if sign in ("?", "p?") or system == "open":
            value = None
        elif i in keep:
            value = sign
        else:
            value = lookup.get((system, sign), sign)
        yield sign, value


def mechanical():
    lookup = key()
    return [(word_label(row), [list(decode_word(row, lookup))]) for row in words()]


def reading():
    result = {}
    for line in contents(SOURCES["reading"]).splitlines():
        if match := re.fullmatch(r"([ABC][1-3])  (.*)", line):
            row, text = match.groups()
            for i, word in enumerate(text.split(), 1):
                result[f"{row}.{i}"] = word
    return result


def literal(glyphs):
    return "".join(value or "?" for _, value in glyphs)


def main(literal_only):
    rows = words()
    edition = reading()
    decoded = {label: words[0] for label, words in mechanical()}
    assert list(edition) == list(decoded)
    supported = mechanical_count = 0
    for label, group in groupby(rows, key=lambda row: row["row"]):
        line = list(group)
        if literal_only:
            print(" ".join(literal(decoded[word_label(row)]) for row in line))
            continue
        print(label, " ".join(row["source"] for row in line), sep="\t")
        for row in line:
            slot = word_label(row)
            glyphs = decoded[slot]
            plain = literal(glyphs)
            status = row["status"]
            assert status in {"read", "literal", "gap"}, slot
            accepted = status == "read"
            assert edition[slot] == (plain if accepted else "[...]"), slot
            if status in {"read", "literal"}:
                assert "?" not in plain, slot
                mechanical_count += 1
            supported += accepted
            print(slot, " ".join(f"{g}:{v or '?'}" for g, v in glyphs),
                  plain, edition[slot], row["status"], sep="\t")
    if not literal_only:
        print(f"Mechanically supported forms: {mechanical_count}/{len(rows)}")
        print(f"Supported word readings: {supported}/{len(rows)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--literal", action="store_true", help="print only the seven mechanical lines")
    main(parser.parse_args().literal)
