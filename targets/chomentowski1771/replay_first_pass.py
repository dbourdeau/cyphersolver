"""Verify frozen inputs and reproduce the two Chomentowski pages and controls."""

import argparse
from contextlib import redirect_stdout
import csv
from hashlib import sha256
import importlib
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
VERIFY = HERE / "verification"
WORKSPACE_PREFIXES = {
    "output/finish_transposition_2026-12-12/": VERIFY,
    "sources/raw/finish_transposition_2026-12-12/": VERIFY / "inputs",
    "sources/raw/solve_biala_family_2026-12-12/": VERIFY / "inputs",
    "output/solve_biala_family_2026-12-12/": VERIFY / "local-freezes",
}
DB_PREFIX = "output/scale_targets_2026-12-12/check/"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def frozen_file(path, db):
    if path.startswith(DB_PREFIX):
        return db / path.removeprefix(DB_PREFIX)
    for prefix, parent in WORKSPACE_PREFIXES.items():
        if path.startswith(prefix):
            name = path.removeprefix(prefix)
            if prefix.startswith("output/finish") and (name.endswith("_PLAN.md") or name == "PLAN.md"):
                return VERIFY / "local-freezes" / name
            return parent / name
    raise ValueError(f"Unknown path in original freeze {path}")


def check_evidence(db):
    locks = VERIFY / "local-freezes"
    for name in ("PRETRAIN", "TRANSFER_LOCK", "CONTINUATION_LOCK", "FOOT_LOCK", "FEBRUARY_LOCK",
                 "SCAN19_INPUTS"):
        for line in (locks / f"{name}.sha256.txt").read_text().splitlines():
            expected, source = line.split(maxsplit=1)
            if source.endswith("chomentowski-144-s19.jpg"):
                # The separately hashed original image remains in the local source archive.
                continue
            target = frozen_file(source, db)
            if digest(target) != expected:
                raise ValueError(f"Original checksum differs for {source}")
    for line in (locks / "held-sources.sha256.txt").read_text().splitlines():
        expected, source = line.split(maxsplit=1)
        if "/targets/deboli1789/clear/" in source and digest(frozen_file(source, db)) != expected:
            raise ValueError(f"Corpus checksum differs for {source}")


def replay_cold(db, work, transfer):
    cold = VERIFY / "cold"
    stencil = db / "targets/piasecki1771/verification/grille_4980_v1.json"
    grid = cold / "cold_grid.txt"
    jobs = (
        ("apply_stencil.py", (grid, stencil), "cold_reading.txt"),
        ("compare_c4.py", (grid, transfer.KEY, work / "biala-full-replay.tsv",
                          work / "cell_comparison.tsv"), "c4_comparison.txt"),
        ("score_cold.py", (VERIFY, grid), "cold_c4_scores.tsv"),
    )
    for script, arguments, filename in jobs:
        sys.argv[:] = [str(cold / script), *map(str, arguments)]
        with (work / filename).open("w") as destination, redirect_stdout(destination):
            runpy.run_path(sys.argv[0], run_name="__main__")
    for filename in ("cold_reading.txt", "c4_comparison.txt", "cell_comparison.tsv", "cold_c4_scores.tsv"):
        if (work / filename).read_bytes() != (cold / filename).read_bytes():
            raise ValueError(f"Independent check differs for {filename}")
    print("The independent scan 18 grid, both stencil replays and matched controls reproduce.")


def sequential_sum(values, start=0):
    """Keep the original left-to-right float accumulation across Python versions."""
    value = start
    for item in values:
        value += item
    return value


def literal_decryption(projections):
    """Render the primary projections and check every group against its source cell."""
    source = (HERE / "transcription_4680_first.txt").read_text(encoding="utf-8")
    grids = [page.splitlines()[1:] for page in source.split("# ")[1:]]
    order = ("3", "0", "2", "1")
    lines = []
    for scan, filename, grid in zip(
        (18, 19), ("biala-full-replay.tsv", "s19-replay.tsv"), grids, strict=True
    ):
        physical = {
            (str(row), str(column)): token
            for row, line in enumerate(grid, 1)
            for column, token in enumerate(line.split(), 1)
        }
        passes = {label: [] for label in order}
        with (projections / filename).open(encoding="utf-8", newline="") as handle:
            for cell in csv.DictReader(handle, delimiter="\t"):
                coordinate = cell["row"], cell["column"]
                if physical.pop(coordinate, None) != cell["token"]:
                    raise ValueError(f"Projection disagrees with scan {scan} at {coordinate}")
                passes[cell["pass"]].append(cell["token"])
        if physical or any(len(tokens) != 100 for tokens in passes.values()):
            raise ValueError(f"Scan {scan} does not project four complete passes")
        for label, tokens in passes.items():
            lines.extend((f"# Scan {scan}, pass {label}", " ".join(tokens)))
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("db", type=Path, help="read-only DB working tree with Piasecki and Deboli files")
    args = parser.parse_args()
    db = args.db.resolve()
    check_evidence(db)

    sys.path.insert(0, str(VERIFY))
    transfer = importlib.import_module("transfer")
    # Python 3.12 sums floats differently. Preserve the frozen transfer.py
    # unchanged and give just that module the original summation rule.
    transfer.sum = sequential_sum
    with TemporaryDirectory(prefix=".replay-", dir=HERE) as work:
        work = Path(work)
        transfer.HERE = work
        transfer.RAW = VERIFY / "inputs"
        transfer.KEY = db / "targets/piasecki1771/key.tsv"
        transfer.DEBOLI = db / "targets/deboli1789/clear"
        transfer.LOCK = work / "TRAIN_CHOICE.json"
        model = transfer.Polish()
        mask = transfer.load_mask()
        pages = transfer.read_witnesses()
        transfer.train(pages, model, mask)
        if transfer.LOCK.read_bytes() != (VERIFY / "TRAIN_CHOICE.json").read_bytes():
            raise ValueError("Replayed February calibration differs from the original frozen choice")
        transfer.measure(pages, model, mask)
        for script in ("continuation", "foot", "february"):
            runpy.run_path(str(VERIFY / f"{script}.py"), run_name="__main__")
        sys.argv[:] = [str(VERIFY / "scan19.py"), str(transfer.RAW / "s19-first-pass.tsv"), str(work)]
        runpy.run_path(sys.argv[0], run_name="__main__")
        for expected in sorted((VERIFY / "results").iterdir()):
            if expected.is_file() and expected.read_bytes() != (work / expected.name).read_bytes():
                raise ValueError(f"Replay differs for {expected.name}")
        if literal_decryption(work).encode("utf-8") != (HERE / "decryption_4680_first.txt").read_bytes():
            raise ValueError("Literal decryption differs from the two replayed projections")
        replay_cold(db, work, transfer)
        other = VERIFY / "cold19"
        if digest(other / "BLIND.tsv") != "42904a99153dac50507109a9883ecfb22806e1e1cae00c6d6e5106b01c8b9e05":
            raise ValueError("Second transcription of scan 19 changed")
        primary = ["row\tgroups"]
        for line in (other / "BLIND.tsv").read_text().splitlines():
            if line.startswith("#"):
                continue
            row, text = line.split("\t")
            primary.append(str(int(row)) + "\t" + " ".join(x.split("|")[0] for x in text.split()))
        if "\n".join(primary) + "\n" != (other / "blind-replay-input.tsv").read_text():
            raise ValueError("Scan 19 second input mismatch")
        alt = work / "second"
        alt.mkdir()
        sys.argv[:] = [str(VERIFY / "scan19.py"), str(other / "blind-replay-input.tsv"), str(alt)]
        runpy.run_path(sys.argv[0], run_name="__main__")
        if (alt / "s19-score.json").read_bytes() != (other / "s19-score.json").read_bytes():
            raise ValueError("Second scan 19 scores differ")
    print("All deposited score, null and projection files reproduce byte-for-byte.")


if __name__ == "__main__":
    main()
