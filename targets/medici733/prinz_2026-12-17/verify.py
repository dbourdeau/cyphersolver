"""Replay the proposed readings using standard Python 3.9+ and no network access."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import hashlib
import re
import sys


ROOT = Path(__file__).resolve().parent


def table(name):
    with (ROOT / (name + ".tsv")).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def expect(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: got {actual!r}, expected {expected!r}")


def unique(rows, field):
    index = {row[field]: row for row in rows}
    expect(len(index), len(rows), field + " identifiers must be unique")
    return index


def join(values):
    return "".join(v for v in values if v != "_")


def main():
    rows = table("positions")
    ledger = table("ledger")
    pos = unique(rows, "position")
    early = unique(table("first-key"), "family")
    key = unique(table("key"), "form")
    words = unique(table("words"), "id")
    lines = unique(table("lines"), "line")
    expect((len(rows), len(ledger), len(early), len(key), len(words), len(lines)),
           (1104, 1104, 98, 162, 368, 38), "table sizes")
    expect(hashlib.sha256((ROOT / "first-key.tsv").read_bytes()).hexdigest(),
           "ed0d5866281db5fd1cd75cfb64090e69f4f46e38d831019fb702a99cf5e2e2ca",
           "first key")
    appearances, anchors, by_line = defaultdict(list), defaultdict(list), defaultdict(list)
    text, early_text, roles = {}, {}, Counter()
    fragments = defaultdict(list)
    for i, (p, obs) in enumerate(zip(rows, ledger), 1):
        a = p["position"]
        expect((int(p["index"]), a, p["line"], p["x"], p["y"]),
               (i, obs["source_position"], a.split(".")[0], obs["x"], obs["y"]), a)
        first = early.get(obs["sign_family"], {})
        early_text[a] = first.get("proposed_value", "?")
        expect((p["source_tag"], p["first_key"]),
               (first.get("tag", "??"), early_text[a]), a + " first pass")
        by_line[p["line"]].append(a)
        form = p["form"]
        if form in ("part", "trace"):
            role = "join" if form == "part" else "trace"
            value = "_"
            if role == "join":
                parent = pos[p["joined_to"]]
                expect(parent["line"], p["line"], a + " continuation")
                expect(parent["form"] in key, True, a + " parent")
        else:
            entry = key[form]
            role, value = entry["role"], entry["value"]
            appearances[form].append(a)
        roles[role] += 1
        expect((role, value), (p["role"], p["value"]), a)
        expect(bool(re.fullmatch("[A-Z]+", value)), role == "letters", a + " letters")
        expect(value == "?", role == "unknown", a + " unknown")
        text[a] = value
        ids = p["anchor"].split()
        if len(ids) > 1:
            expect((len(ids), len(value)), (2, 2), a + " shared syllable")
        for j, label in enumerate(ids):
            anchors[label].append(a)
            if value != "_":
                fragments[label].append(value[j] if len(ids) > 1 else value)

    expect(roles, Counter(letters=881, silent=193, stop=4, join=14, trace=5, unknown=7),
           "roles")
    for form, k in key.items():
        occur = appearances[form]
        expect((occur, len(occur)), (k["positions"].split(), int(k["occurrences"])), form)
        grades = Counter(pos[a]["grade"] for a in occur)
        expect([grades[g] for g in "ABC?"],
               [int(k[s]) for s in ("strong", "probable", "tentative", "open")], form)

    expect(list(by_line), list(lines), "line order")
    printable = (ROOT / "lines.md").read_text(encoding="utf-8")
    for name, row in lines.items():
        span = by_line[name]
        expect((span[0], span[-1], len(span)), (row["first"], row["last"], int(row["count"])), name)
        raw = join(text[a] for a in span)
        expect(raw, row["revised"], name + " decryption")
        expect(raw, row["segmented"].replace("-", "").replace(" ", ""), name + " spacing")
        expect(join(early_text[a] for a in span), row["first_key"], name + " first reading")
        block = printable.split("\n### " + name + "\n", 1)[1].split("```text\n", 1)[1].split("\n```", 1)[0]
        expect("stream  " + raw in block.splitlines(), True, name + " display text")
        for tag, column in (("form", "form"), ("value", "value"), ("grade", "grade"), ("first", "source_tag")):
            fields = [v for line in block.splitlines() if line.startswith(tag + " ")
                      for v in line.split()[1:]]
            expect(fields, [pos[a][column] for a in span], name + " " + column)
        if "--lines" in sys.argv:
            print(f"{name:>3}   {raw}")

    expect(list(anchors), list(words), "word order")
    for i, (label, word) in enumerate(words.items(), 1):
        expect((i, anchors[label], "".join(fragments[label])),
               (int(word["unit"]), word["positions"].split(), word["reading"]), "word " + label)
        worst = max((pos[a]["grade"] for a in anchors[label]), key="ABC?".index)
        expect(worst, word["sign_floor"], label + " minimum")
        expect("ABC?".index(word["grade"]) >= "ABC?".index(worst), True, label + " grade")
    expect(join(text.values()), "".join(w["reading"] for w in words.values()), "all words")
    expect(dict(Counter(w["grade"] for w in words.values())),
           {"A": 241, "B": 110, "C": 11, "?": 6}, "word grades")
    cases = [(r["id"], r["grade"]) for r in table("open-cases")]
    expect(cases, [(k, w["grade"]) for k, w in words.items() if w["grade"] in "C?"], "open cases")
    last = list(early_text.values())[1005:]
    expect((len(last), last.count("?"), last.count("_"), len(join(last).replace("?", ""))),
           (99, 23, 22, 96), "first key on the last four lines")
    expect(join(text[f"v3.{n}"] for n in range(13, 21)), "INSCRIPTIS", "worked example")
    print("Checked 1,104 positions, 162 key forms, 38 lines and 368 words or fragments.")
    print("241 strong, 110 probable, 11 tentative and 6 open. Seven unknown positions remain.")
    print("The checks reproduce the proposed text. Historical readings still require review.")


if __name__ == "__main__":
    main()
