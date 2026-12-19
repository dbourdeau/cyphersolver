"""Regenerate and compare all archived SALAMBO 7295 search trials."""

import argparse
import csv
from hashlib import sha256
import os
from pathlib import Path
import re
import struct
import subprocess
import sys

SEARCH = Path(__file__).resolve().parent
EVIDENCE = SEARCH.parent / "evidence"
STEMS = {"joint": 180, "align": 108, "river": 40}
ENV = dict(os.environ, GIT_NO_LAZY_FETCH="1", PYTHONDONTWRITEBYTECODE="1")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_sources(repository):
    entries = (SEARCH / "sources-hashes.txt").read_text().splitlines()
    for entry in entries:
        expected, name = entry.split(maxsplit=1)
        path = repository / name
        require(path.is_file() and digest(path) == expected, f"Model source mismatch: {name}")
    print(f"{len(entries)} model inputs verified.", flush=True)


def build_streams(work):
    streams = work / "streams"
    streams.mkdir()
    hand, typed = [(EVIDENCE / f"p{page}-rows.txt").read_text().split() for page in (13, 11)]
    require(len(hand) == len(typed) == 42, "Expected 42 written groups in each witness")
    require(typed[11] == "URLY" and typed[21] == "EOOTTI", "Preserve original 4+6 groups")
    primary = "".join(hand)
    literal = "".join(typed)
    typed[11], typed[21] = "URL?Y", "EOTTI"
    aligned = "".join(typed)

    def merge(left, right, mask_conflicts):
        return "".join(b if a == "?" else "?" if mask_conflicts and b not in (a, "?") else a
                       for a, b in zip(left, right))

    values = {
        "7295type.txt": literal,
        "7295joint.txt": merge(primary, literal, False),
        "7295mask.txt": merge(primary, literal, True),
        "7295tr.txt": aligned,
        "7295merge.txt": merge(primary, aligned, False),
        "7295agree.txt": merge(primary, aligned, True),
    }
    expected = dict((name, value) for value, name in
                    (line.split(maxsplit=1) for line in (SEARCH / "stream-hashes.txt").read_text().splitlines()))
    require(set(values) == set(expected), "Unexpected archived stream set")
    for name, stream in values.items():
        require(re.fullmatch("[A-Z?]{210}", stream), f"Malformed input {name}")
        output = streams / name
        output.write_bytes((stream + "\n").encode("ascii"))
        require(digest(output) == expected[name], f"Stream hash mismatch: {name}")
        print(f"{name}: 210 positions, {stream.count('?')} masks, SHA-256 verified.")


def rebuild_model(repository, work):
    raw = work / "marginal-as-built.bin"
    subprocess.run([sys.executable, "-IB", str(SEARCH / "model.py"), str(repository), str(raw)],
                   env=ENV, check=True)
    payload = raw.read_bytes()
    require(sys.byteorder == "little" and len(payload) == 4 * 27**4, "Expected a little-endian float32 table")
    all_masked = struct.unpack("<f", payload[-4:])[0]
    require(abs(all_masked) <= 1e-12, f"Unexpected all-masked log ratio: {all_masked}")
    # The exact ratio for four masks is 1 because both probability tables sum to 1.
    normalized = work / "marginal.bin"
    normalized.write_bytes(payload[:-4] + struct.pack("<f", 0.0))
    expected = (SEARCH / "model-hashes.txt").read_text().split()[0]
    require(digest(normalized) == expected, "Rebuilt table differs from the archived model")
    print(f"Model SHA-256 verified. All-masked cell {all_masked:.17g} → 0.", flush=True)
    return normalized


def trial_rows(path, expected_count):
    with path.open(encoding="ascii", newline="") as handle:
        records = list(csv.reader(handle, delimiter="\t"))
    require(len(records) == expected_count and all(len(row) == 6 for row in records),
            f"Expected {expected_count} six-field records in {path}")
    indexed = {(row[0], int(row[2]), int(row[1])): row for row in records}
    require(len(indexed) == expected_count, f"Duplicate trial identity in {path}")
    return indexed


def refit(work, model, compiler, workers):
    exe = work / "fit"
    subprocess.run([compiler, "-O3", "-std=c++17", "-march=native", str(SEARCH / "fit.cpp"), "-o", str(exe)],
                   env=ENV, check=True)
    for stem, count in STEMS.items():
        actual_path = work / f"{stem}.tsv"
        with (EVIDENCE / f"{stem}.jobs").open("rb") as jobs, actual_path.open("wb") as output:
            subprocess.run([str(exe), str(workers), str(model)], cwd=work, env=ENV,
                           stdin=jobs, stdout=output, check=True)
        actual = trial_rows(actual_path, count)
        expected = trial_rows(EVIDENCE / f"{stem}.tsv", count)
        require(actual == expected, f"Archived and rebuilt trials differ in {stem}")
        with (work / f"{stem}.sorted.tsv").open("w", encoding="ascii", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerows(actual[identity] for identity in sorted(actual))
        print(f"{stem}: {count} exact rows, including scores, permutations and projections.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path, help="read-only repository tree with the pinned model inputs")
    parser.add_argument("work", type=Path, help="new disposable output directory outside the repository")
    parser.add_argument("--compiler", default="clang++")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    repository, work = args.repository.resolve(), args.work.resolve()
    require(work != repository and repository not in work.parents,
            "Use an output directory outside the model repository")
    require(args.workers >= 1, "At least one worker thread is required")
    verify_sources(repository)
    work.mkdir(parents=True)
    build_streams(work)
    model = rebuild_model(repository, work)
    refit(work, model, args.compiler, args.workers)


if __name__ == "__main__":
    main()
