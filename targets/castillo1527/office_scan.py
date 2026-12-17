"""Scan the last four verso lines using only the reader's own labels."""
import argparse
import gzip
import json
import re
from pathlib import Path

from capacity_check import normalize, sign_evidence
from replay import HERE, rows


def vocabulary(path):
    if path:
        entries = re.findall(r"[^\W\d_]+", path.read_text(encoding="utf8"))
    else:
        with gzip.open(HERE.parents[1] / "lang/lexicons/es.json.gz", "rt") as f:
            entries = json.load(f)
    return sorted({normalize(w) for w in entries if w.isalpha()})


def training():
    return [w for w in rows("word_alignment.tsv")
            if 366 <= int(w["first"]) and int(w["last"]) <= 540
            and w["status"] == "read"]


def mask(exclude):
    lines = (HERE / "verso_collation/reader.tsv").read_text().splitlines()
    raw = [s for line in lines for s in line.split()[1:] if s != "/"]
    assert len(raw) == 241 and sum(len(line.split())-1 for line in lines[:10]) == 175
    words = [w for w in training() if int(w["first"]) not in exclude]
    evidence = sign_evidence([None] * 365 + raw, words)
    return "".join(next(iter(evidence[s])) if len(evidence[s]) == 1 else "?"
                   for s in raw[175:])


def matches(pattern, entries):
    check = re.compile(pattern.replace("?", ".")).fullmatch
    return [(word, i+1) for word in entries if len(word) == 10
            for i in range(10) if check(word[:i] + word[i+1:])]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path)
    words = vocabulary(parser.parse_args().corpus)
    print(len(words), "forms")
    for omit in [(), (492,), (446,), (446, 492)]:
        text = mask(omit)
        print(omit, text)
        for i in range(len(text)-8):
            pattern = text[i:i+9]
            hits = matches(pattern, words)
            if hits:
                print(541+i, pattern, hits)

    baseline = mask(())[9:18]
    print("Withhold each of", len(training()), "training words. Changed masks at 550:")
    for w in training():
        start = int(w["first"])
        changed = mask((start,))[9:18]
        if changed != baseline:
            print(start, w["reading"], changed, matches(changed, words))
