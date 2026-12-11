"""Reproduce the one-letter-per-sign trial. Supply Gutenberg ebook 56498 as a local .txt."""
import argparse
import csv
import hashlib
from itertools import groupby
import random
import re
import subprocess
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ALPHABET = "abcdefghilmnopqrstuz"


def normalize(text):
    folded = unicodedata.normalize("NFKD", text.lower()).replace("v", "u").replace("j", "i")
    return "".join(c for c in folded if c in ALPHABET)


def write_model(source, output):
    body = re.split(r"\*\*\* (?:START|END) OF .*?\*\*\*", source, flags=re.I)[1]
    # The opening prologue is a reproducible cut after the edition's front matter.
    body = body[body.index("La favola"):]
    data = np.array([ALPHABET.index(c) for c in normalize(body)], dtype=np.int32)
    length = len(ALPHABET)
    prev = ((np.bincount(data, minlength=length) + 1) / (len(data) + length)).reshape(1, -1)
    tables = [np.log(prev.ravel())]
    for order in range(2, 5):
        indices = np.zeros(len(data) - order + 1, dtype=np.int32)
        for j in range(order):
            indices = indices * length + data[j:j + len(indices)]
        counts = np.bincount(indices, minlength=length ** order).reshape(-1, length)
        backoff = prev[np.arange(len(counts)) % len(prev)]
        prev = (counts + 12 * backoff) / (counts.sum(axis=1, keepdims=True) + 12)
        tables.append(np.log(prev.ravel()))
    np.concatenate(tables).astype("float32").tofile(output)


def control_734():
    folder = TARGET.parent / "medici1521"
    with (folder / "KEY.tsv").open(encoding="utf-8") as handle:
        gold = {r["sign_id"]: r["value"] for r in csv.DictReader(handle, delimiter="\t")}
    rows = []
    for line in (folder / "transcription-revised.txt").read_text(encoding="utf-8").splitlines():
        if re.match(r"^\d+ ", line):
            tokens = re.sub(r"\[[^\]]+\]", "", line).split()[1:]
            rows.append([p for p in tokens if gold[p] not in ("<NULL>", "?")])
    return rows, gold


def synthetic(rows):
    source = TARGET.parent / "pandolfini1515/work/reading_666_readside.txt"
    size = sum(map(len, rows))
    text = normalize(re.sub(r"\[[^\]]*\]", "", source.read_text(encoding="utf-8")))[:size]
    if len(text) != size:
        raise ValueError("Positive-control plaintext is too short")
    weights = Counter(p for row in rows for p in row if p != "?")
    counts = Counter(text)
    # Greedily allocate observed family sizes to letters in proportion to
    # their share of this independent sample. No experimental key is used.
    letters = sorted(counts)
    remaining = {c: sum(weights.values()) * counts[c] / size for c in letters}
    bins = {c: [] for c in letters}
    for p in sorted(weights, key=lambda p: -weights[p]):
        c = max(letters, key=remaining.get)
        bins[c].append(p)
        remaining[c] -= weights[p]
    for c in letters:
        if not bins[c]:
            donor = max(letters, key=lambda t: len(bins[t]))
            bins[c].append(bins[donor].pop())
    rng = random.Random(733)
    stream = iter(text)
    result = []
    for row in rows:
        encoded = []
        for p in row:
            options = bins[next(stream)]
            k = rng.choices(options, weights=[weights[x] for x in options])[0]
            encoded.append(k if p != "?" else "?")
        result.append(encoded)
    return result, {p: c for c, signs in bins.items() for p in signs}


def shuffled(rows):
    rng = random.Random(733)
    output = []
    for row in rows:
        known = [p for p in row if p != "?"]
        rng.shuffle(known)
        values = iter(known)
        output.append([next(values) if p != "?" else "?" for p in row])
    return output


def trial(folder, name, rows, cut, gold=None):
    vocab = sorted({p for row in rows for p in row if p != "?"})
    ids = {p: str(i) for i, p in enumerate(vocab)}
    lines = [" ".join(vocab)] + [" ".join(ids.get(p, "-1") for p in row) for row in rows]
    infile = folder / "input"
    infile.write_text("\n".join(lines) + "\n", encoding="utf-8")
    output = subprocess.check_output([str(folder / "fit"), str(folder / "model"),
                                      str(infile), str(cut), "60", "60000"], text=True)
    header, *entries = output.splitlines()
    _, heldout, windows = header.split()
    summary = f"{name}: held-out log score {heldout}, {windows} supported windows"
    if gold:
        recovered = {p: c for p, c, freq in (line.split() for line in entries) if int(freq)}
        truth = [p for row in rows[cut:] for p in row if p != "?"]
        correct = sum(recovered.get(p) == normalize(gold[p]) for p in truth)
        summary += f", {correct}/{len(truth)} exposed held-out positions correct"
    print(summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("--coordinates", type=Path, help="use a sign-family TSV exported by last_line.py")
    args = parser.parse_args()
    digest = hashlib.sha256(args.book.read_bytes()).hexdigest()
    print("Training book SHA-256", digest)
    if digest != "b149ce46461b057e8cf920c9101235416e30a13cd547fddfe68154edbbceef61":
        print("Training file differs from the recorded edition. Scores may change.")
    if args.coordinates:
        with args.coordinates.open(encoding="utf-8") as handle:
            by_line = groupby(csv.DictReader(handle, delimiter="\t"),
                              key=lambda r: (r["surface"], r["cipher_line"]))
            ledger = [(face, [r["sign_family"] for r in group]) for (face, _), group in by_line]
    else:
        with (TARGET / "transliteration.tsv").open(encoding="utf-8") as handle:
            ledger = [(r["face"], r["signs"].split()) for r in csv.DictReader(handle, delimiter="\t")]
    cut = sum(face == "r" for face, _ in ledger)
    if not 0 < cut < len(ledger) or [face for face, _ in ledger] != ["r"] * cut + ["v"] * (len(ledger) - cut):
        parser.error("expected the recto lines followed by the verso lines")
    rows = [line for _, line in ledger]
    actual, gold = control_734()
    simulated, truth = synthetic(rows)
    with tempfile.TemporaryDirectory() as scratch:
        folder = Path(scratch)
        write_model(args.book.read_text(encoding="utf-8"), folder / "model")
        subprocess.run(["c++", "-O3", "-std=c++17", str(HERE / "fit.cpp"),
                        "-o", str(folder / "fit")], check=True)
        trial(folder, "733", rows, cut)
        trial(folder, "733 shuffled", shuffled(rows), cut)
        trial(folder, "734 (known nulls removed)", actual, len(actual) // 2, gold)
        trial(folder, "734 shuffled", shuffled(actual), len(actual) // 2)
        trial(folder, "Synthetic one-letter homophones", simulated, cut, truth)


if __name__ == "__main__":
    main()
