"""Replay no. 30 alone. Run directly to check the text, counts, controls and derived files."""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="KEY.tsv", transcription="TRANSCRIPTION.txt", reading="reading.md")
ALPHABET = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


def read(name):
    return (HERE / name).read_text(encoding="utf-8")


def key():
    rows = list(csv.reader(read(SOURCES["key"]).splitlines(), delimiter="\t"))
    assert rows[0] == ["group", "N", "O", "M", "A"]
    assert len(rows) == 28
    table = {}
    for n, (group, *values) in enumerate(rows[1:], 1):
        assert group == f"{n:02}" and len(values) == 4
        for i, (v, offset) in enumerate(zip(values, (15, 17, 14, 2))):
            assert v.upper() == ALPHABET[(offset - n - 1) % 27]
            table[i, group] = v
    return table


def decode(groups, table):
    return [(f"{i % 4 + 1}:{g}", table.get((i % 4, g))) for i, g in enumerate(groups)]


def mechanical():
    table = key()
    body = " ".join(s for s in read(SOURCES["transcription"]).splitlines() if not s.startswith("#"))
    for n, run in enumerate(body.split("/"), 1):
        yield f"run {n}", [decode(run.split(), table)]


def reading():
    spans = re.findall(r"\*\*(.+?)\*\*", read(SOURCES["reading"]))
    return {f"run {i}": span for i, span in enumerate(spans, 1)}


def check(write=False):
    table = key()
    examples = csv.DictReader(read("witnesses.tsv").splitlines(), delimiter="\t")
    for row in examples:
        letters = "".join(v for _, v in decode(row["figures"].split(), table))
        assert letters.upper() == row["literal"], (row["source"], letters)
    spans = reading()
    runs = dict(mechanical())
    assert spans.keys() == runs.keys() and len(runs) == 36
    pairs = ["# model: es-modern", "# source: TRANSCRIPTION.txt and KEY.tsv",
             "# note: column:figure. Breaks isolate runs. 28 is outside the table."]
    lines = []
    exact = short = 0
    repairs = []
    for label, (units,) in runs.items():
        literal = "".join(v or "?" for _, v in units)
        lines.extend([label + "   " + " ".join(u.split(":")[1] for u, _ in units),
                      " " * (len(label) + 3) + "  ".join(literal.upper()), ""])
        if label != "run 1":
            pairs.append("break\t?")
        pairs.extend(f"{u}\t{v or '?'}" for u, v in units)
        pos = 0
        for word in spans[label].split():
            plain = word.strip("[].,").lower().translate(str.maketrans("áéíóú", "aeiou"))
            raw = literal[pos:pos+len(plain)]
            assert len(raw) == len(plain)
            if word.startswith("[") and word.endswith("]"):
                diffs = [i for i, (x, y) in enumerate(zip(raw, plain)) if x != y]
                assert len(diffs) == 1
                j = pos + diffs[0]
                repairs.append((label, j+1, units[j][0], raw, plain))
            else:
                assert plain == raw, (label, plain, raw)
                if word.endswith("."):
                    assert plain in ("ing", "fco", "a", "sr")
                    short += 1
                else:
                    exact += 1
            pos += len(plain)
        assert pos == len(literal)
    assert (exact, len(repairs), short) == (104, 6, 4)
    count = sum(len(r[0]) for r in runs.values())
    assert count == 578
    for name, content in [("decryption.txt", lines), ("validation.tsv", pairs)]:
        text = "\n".join(content).rstrip() + "\n"
        if write:
            (HERE / name).write_text(text, encoding="utf-8")
        assert read(name) == text, name
    for row in repairs:
        print(*row)
    print(count, "figures,", exact, "exact,", len(repairs), "repaired, 0 unread,", short, "short forms")
    if (HERE / "profile.json").exists():
        outcome = json.loads(read("profile.json"))["outcome"]
        doc, = outcome["texts"]
        assert doc["cipher_words"] == exact + len(repairs) and doc["holes"] == len(repairs)
        assert doc["read_share"] == outcome["fraction_read"] == exact / doc["cipher_words"]


if __name__ == "__main__":
    check("--write" in sys.argv)
