"""Project the frozen visual transcription of scan 19 with the prior stencil."""

import argparse
import csv
import json
from pathlib import Path
import random
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("transcript", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    import transfer

    with args.transcript.open(newline="") as source:
        records = list(csv.DictReader(source, delimiter="\t"))
    rows = [record["groups"].split() for record in records]
    if [int(record["row"]) for record in records] != list(range(1, 21)):
        raise ValueError("Expected each physical row from 1 to 20")
    if any(len(row) != 20 for row in rows):
        raise ValueError("Expected 20 groups in each row")

    lock = json.loads(transfer.LOCK.read_text())
    if lock["key_sha256"] != transfer.key_digest() or lock["pass_order"] != list(transfer.PASS_ORDER):
        raise ValueError("Frozen mask or pass order has changed")
    base = transfer.load_mask()
    advance = transfer.validate_mask(base)
    angle, mirror = lock["rotation"] // 90, lock["mirror"]
    mask = transfer.orient(base, angle, mirror)
    routes = transfer.phase_order(mask, len(rows))
    model = transfer.Polish()
    observed = model.measure(transfer.apply_routes(rows, routes))
    rng = random.Random(transfer.ORDER_SEED + 19)
    row_scores = [
        model.measure(transfer.apply_routes([rng.sample(row, len(row)) for row in rows], routes))
        for _ in range(999)
    ]
    mask_scores = []
    for alternative in transfer.sample_masks(199, transfer.MASK_SEED, advance):
        other = transfer.phase_order(transfer.orient(alternative, angle, mirror), len(rows))
        mask_scores.append(model.measure(transfer.apply_routes(rows, other)))

    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "s19-replay.tsv").open("w", newline="") as destination:
        writer = csv.writer(destination, delimiter="\t", lineterminator="\n")
        writer.writerow(("pass", "row", "column", "token"))
        for phase, coordinates in zip(transfer.PASS_ORDER, routes):
            writer.writerows((phase, r + 1, c + 1, rows[r][c]) for r, c in coordinates)
    with (args.out / "s19-nulls.tsv").open("w", newline="") as destination:
        writer = csv.writer(destination, delimiter="\t", lineterminator="\n")
        writer.writerow(("null", "trial", "score"))
        for name, scores in (("within row", row_scores), ("physical C4", mask_scores)):
            writer.writerows((name, i, score) for i, score in enumerate(scores, 1))
    summary = {"cells": 400, "score": observed, "controls": {}}
    for name, scores in (("within row", row_scores), ("physical C4", mask_scores)):
        ordered = sorted(scores)
        summary["controls"][name] = {
            "n": len(scores),
            "ge": sum(item >= observed for item in scores),
            "p99": ordered[(99 * len(scores) + 99) // 100 - 1],
            "max": ordered[-1],
        }
    (args.out / "s19-score.json").write_text(json.dumps(summary, indent=2) + "\n")
    for phase, tokens in zip(transfer.PASS_ORDER, transfer.apply_routes(rows, routes)):
        print(phase, " ".join(tokens))
    print(json.dumps(summary))


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    main()
