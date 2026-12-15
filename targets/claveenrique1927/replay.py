"""Replay Nogales no. 30 and Cajeme no. 12. Run directly to check the text, counts, controls and derived files."""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="KEY.tsv", transcription=["TRANSCRIPTION.txt", "cajeme/transcription.txt"],
               reading=["reading.md", "cajeme/reading.md"])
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


def groups(path):
    body = " ".join(s for s in read(path).splitlines() if not s.startswith("#"))
    return [run.split() for run in body.split("/")]


def mechanical():
    table = key()
    for prefix, path in zip(("run", "Cajeme"), SOURCES["transcription"]):
        for n, run in enumerate(groups(path), 1):
            yield f"{prefix} {n}", [decode(run, table)]


def literal_spans():
    spans = re.findall(r"\*\*(.+?)\*\*", read(SOURCES["reading"][0]))
    result = {f"run {i}": span for i, span in enumerate(spans, 1)}
    june = re.findall(r"⟦([^⟧]+)⟧", read(SOURCES["reading"][1]))
    result.update({f"Cajeme {i}": span for i, span in enumerate(june, 1)})
    return result


def reading():
    spans = literal_spans()
    # The generic aligner can assign the extra g to either copy. Mark the
    # whole repaired word here, retaining Kellog[g] for the strict audit.
    spans["Cajeme 6"] = spans["Cajeme 6"].replace("Kellog[g]", "[Kellogg]")
    return spans


def check_cajeme(table, pairs, spans):
    runs = groups("cajeme/transcription.txt")
    assert list(map(len, runs)) == [16, 14, 17, 19, 13, 18]
    assert runs[2][-1] == runs[3][0] == "14"
    joined = "".join(v for _, v in decode(runs[2] + runs[3], table))
    assert joined[17:] == "ciuqobgnnnwpkbbpqis"
    print("Without the break specified on p. 52:", joined[17:])
    # The two supplied letters have no group. In juicdos, the 25 itself is present.
    changes = {"op[i]nión": "opnion", "juic[i]os": "juicdos", "Kellog[g]": "kellog"}
    lines = ["sheet_line\trun\tfigures\tliteral"]
    exact = holes = 0
    for i, run in enumerate(runs, 1):
        units = decode(run, table)
        pairs.append("break\t?")
        pairs.extend(f"{u}\t{v}" for u, v in units)
        literal = "".join(v for _, v in units)
        words = spans[f"Cajeme {i}"].split()
        raw = "".join(changes.get(w, w) for w in words).translate(str.maketrans("áéíóú", "aeiou"))
        assert literal == raw and (i != 6 or run[7] == "25")
        exact += sum("[" not in w for w in words)
        holes += sum(w in changes for w in words)
        offset = 0
        for line, width in PLAN[i-1]:
            end = offset + width
            lines.append(f"{line}\t{i}\t{' '.join(run[offset:end])}\t{literal[offset:end]}")
            offset = end
        assert offset == len(units)
    assert (exact, holes) == (16, 3)
    print("Cajeme:", exact, "exact,", holes, "repaired")
    return lines


PLAN = [[(1,7),(2,9)], [(2,11),(3,3)], [(3,17)], [(4,19)], [(4,1),(5,12)], [(5,8),(6,10)]]


def check(write=False):
    table = key()
    examples = csv.DictReader(read("witnesses.tsv").splitlines(), delimiter="\t")
    for row in examples:
        letters = "".join(v for _, v in decode(row["figures"].split(), table))
        assert letters.upper() == row["literal"], (row["source"], letters)
    spans = literal_spans()
    runs = dict(mechanical())
    assert spans.keys() == runs.keys() and len(runs) == 42
    pairs = ["# model: es-modern", "# source: TRANSCRIPTION.txt, cajeme/transcription.txt and KEY.tsv",
             "# note: column:figure. Breaks isolate runs. 28 is outside the table."]
    lines = []
    exact = short = 0
    repairs = []
    for label, (units,) in runs.items():
        if label.startswith("Cajeme"):
            continue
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
    count = sum(len(r[0]) for name, r in runs.items() if name.startswith("run "))
    assert count == 578
    cajeme = check_cajeme(table, pairs, spans)
    for name, content in [("decryption.txt", lines), ("cajeme/decryption.tsv", cajeme), ("validation.tsv", pairs)]:
        text = "\n".join(content).rstrip() + "\n"
        if write:
            (HERE / name).write_text(text, encoding="utf-8")
        assert read(name) == text, name
    for row in repairs:
        print(*row)
    print(count, "figures,", exact, "exact,", len(repairs), "repaired, 0 unread,", short, "short forms")
    if (HERE / "profile.json").exists():
        outcome = json.loads(read("profile.json"))["outcome"]
        doc, june = outcome["texts"]
        assert doc["cipher_words"] == exact + len(repairs) and doc["holes"] == len(repairs)
        assert doc["read_share"] == exact / doc["cipher_words"]
        assert june["cipher_words"] == 19 and june["holes"] == 3
        assert june["read_share"] == 16 / 19 and outcome["fraction_read"] == (exact + 16) / 129


if __name__ == "__main__":
    check("--write" in sys.argv)
