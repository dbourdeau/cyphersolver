"""Regenerate the Warsaw 6705 width screen, layout trials and matched controls."""
import argparse
from array import array
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ALPHABET = {letter: i for i, letter in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ?")}
RUNS = (("next6705", "fit", 48), ("edited", "fit", 10), ("follow2", "variable", 32),
        ("rev", "variable", 30), ("6705v", "variable", 40))


def check_hashes(manifest, base):
    for line in manifest.read_text(encoding="ascii").splitlines():
        expected, name = line.split(maxsplit=1)
        actual = sha256((base / name).read_bytes()).hexdigest()
        assert actual == expected, (name, expected, actual)


def objective(projection, weights):
    state = 27 ** 3 - 1
    total = 0.0
    for glyph in projection:
        index = state * 27 + ALPHABET[glyph]
        total += weights[index]
        state = index % 27 ** 3
    return total / len(projection)


def trials(path):
    with path.open(encoding="ascii", newline="") as stream:
        return sorted(csv.reader(stream, delimiter="\t"))


def verify_trials(stem, kind, expected, work, workers, weights):
    with (HERE / f"{stem}.jobs").open("rb") as jobs, (work / f"{stem}.tsv").open("wb") as out:
        subprocess.run([str(work / kind), str(workers), str(work / "marginal.bin")],
                       cwd=work, stdin=jobs, stdout=out, check=True)
    fresh = trials(work / f"{stem}.tsv")
    archived = trials(HERE / f"{stem}.tsv")
    assert fresh == archived and len(fresh) == expected, stem

    observed, shuffled = [], []
    for row in archived:
        name, trial, width, saved_score, key, projection, *gap = row
        width = int(width)
        rank = [int(value) for value in key.split(",")]
        assert sorted(rank) == list(range(width))
        wire = "".join(projection[rank.index(i)::width] for i in range(width))
        raw = (HERE / "streams" / (name + ".txt")).read_text(encoding="ascii").strip()
        if gap:
            offset = int(gap[0])
            count = len(projection) - len(raw)
            assert offset % 5 == 0 and wire[offset:offset + count] == "?" * count
            wire = wire[:offset] + wire[offset + count:]
        assert Counter(raw) == Counter(wire) and len(raw) == len(wire), (stem, name, trial)
        assert [i for i, ch in enumerate(wire) if ch == "?"] == [i for i, ch in enumerate(raw) if ch == "?"]
        score = objective(projection, weights)
        assert abs(score - float(saved_score)) < 6e-6, (stem, name, saved_score, score)
        if trial == "0":
            assert raw == wire
            observed.append((score, name, width))
        else:
            shuffled.append((score, name, width))
    best, null = max(observed), max(shuffled)
    print(f"{stem}: {len(fresh)} identical rows; best historical {best[0]:.8f} {best[1]} w{best[2]}; "
          f"best of {len(shuffled)} shuffles {null[0]:.8f} {null[1]} w{null[2]}", flush=True)



def verify_offsets(weights):
    winner, = [r for r in trials(HERE / "6705v.tsv") if r[1] == "0"]
    rank = list(map(int, winner[4].split(",")))
    wire = (HERE / "streams/6705revpair0.txt").read_text(encoding="ascii").strip()
    indices = sorted(range(len(wire) + 1), key=lambda i: (rank[i % len(rank)], i))

    def projection(padded):
        plain = [""] * len(padded)
        for i, ch in zip(indices, padded):
            plain[i] = ch
        return "".join(plain)

    placements = []
    for offset in range(len(wire) + 1):
        plain = projection(wire[:offset] + "?" + wire[offset:])
        placements.append((objective(plain, weights), offset, plain))
    best = sorted(placements, reverse=True)[:5]
    saved = [[str(offset), f"{score:.8f}", plain] for score, offset, plain in best]
    assert sorted(saved) == trials(HERE / "tail-near.tsv")
    assert sum(len(set(chars)) == 1 for chars in zip(*(row[2] for row in best))) == 521
    print("Fixed-rank sweep: all 526 tail placements checked; saved five strongest reproduced.")
    for letters in ("??", "R?", "?O", "RO"):
        plain = projection(wire[:378] + letters + wire[380:] + "?")
        print(f"Stain {letters}: {objective(plain, weights):.8f}, {plain[376:382]}, {plain[403:408]}")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("repo", type=Path, help="DB repository tree holding the hashed reference corpus")
    cli.add_argument("work", type=Path, help="new directory for generated files")
    cli.add_argument("--workers", type=int, default=4)
    args = cli.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    assert args.workers > 0
    work.mkdir()
    shutil.copytree(HERE / "streams", work / "streams")
    check_hashes(HERE / "source-hashes.txt", repo)
    subprocess.run([sys.executable, "-IB", str(HERE / "model.py"), str(repo), str(work / "marginal.bin")],
                   check=True)
    check_hashes(HERE / "model-hash.txt", work)
    print("All model inputs and regenerated model verified.", flush=True)
    for kind in ("fit", "variable"):
        subprocess.run(["clang++", "-O3", "-std=c++17", "-march=native", "-pthread",
                        str(HERE / (kind + ".cpp")), "-o", str(work / kind)], check=True)
    weights = array("f")
    weights.frombytes((work / "marginal.bin").read_bytes())
    assert len(weights) == 27 ** 4
    for stem, kind, expected in RUNS:
        verify_trials(stem, kind, expected, work, args.workers, weights)
    verify_offsets(weights)


if __name__ == "__main__":
    main()
