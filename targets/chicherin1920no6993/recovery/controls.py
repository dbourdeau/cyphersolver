"""Check recorded search rows and all 690 fixed-order gap placements."""
import argparse
from array import array
from collections import Counter
from hashlib import sha256
from pathlib import Path
import sys

RECOVERY = Path(__file__).resolve().parent
sys.path.insert(0, str(RECOVERY.parent))
from replay import column_map, configure, project, table, text, verified


def score(projection, weights):
    state = 27**3 - 1
    total = 0.0
    for letter in projection:
        state = state * 27 + (26 if letter == "?" else ord(letter) - ord("A"))
        total += weights[state]
        state %= 27**3
    return total / len(projection)


def check_trials(name, raw, weights, gap=0):
    rows = table(f"recovery/{name}.tsv", headed=False)
    for label, trial, width, saved_score, key, plaintext, *offset in rows:
        rank = [int(v) for v in key.split(",")]
        assert label == "6701ink" and sorted(rank) == list(range(int(width)))
        assert len(plaintext) == len(raw) + gap
        wire = "".join(plaintext[i] for i in column_map(len(plaintext), rank))
        if gap:
            pivot, = [int(v) for v in offset]
            assert 0 <= pivot <= len(raw) and pivot % 5 == 0
            assert wire[pivot:pivot + gap] == "?" * gap
            wire = wire[:pivot] + wire[pivot + gap:]
        else:
            assert not offset
        assert Counter(wire) == Counter(raw)
        if trial == "0":
            assert wire == raw
        assert abs(score(plaintext, weights) - float(saved_score)) < 6e-6
    print(f"{name}: verified {len(rows)} literal inverses or shuffled inventories and per-cell scores.")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    args = parser.parse_args()
    model = args.model.read_bytes()
    assert sha256(model).hexdigest() == text("recovery/model-hash.txt").split()[0]
    weights = array("f")
    weights.frombytes(model)
    if sys.byteorder != "little":
        weights.byteswap()
    assert len(weights) == 27**4
    rank, gap, seam = configure()
    spans, _ = verified()
    raw, projection = text("ciphertext.txt"), text("decryption.txt")
    rawfits = check_trials("next6701", raw, weights)
    widthfits = check_trials("ella", raw, weights, gap)
    deepfits = check_trials("elladeep", raw, weights, gap)
    assert sorted(int(row[1]) for row in deepfits) == list(range(40))
    fixed_rank = ",".join(map(str, rank))
    winner = max((row for row in widthfits if row[1] == "0"), key=lambda row: float(row[3]))
    observed, = (row for row in deepfits if row[1] == "0")
    assert winner == observed and winner[4:] == [fixed_rank, projection, str(seam)]
    assert max((float(row[3]), int(row[2])) for row in rawfits if row[1] == "0") == (-0.0452279, 31)
    assert max(float(row[3]) for row in deepfits if row[1] != "0") == -0.0485737

    sweep = []
    for offset in range(len(raw) + 1):
        candidate = project(raw, rank, offset, gap)
        sweep.append((score(candidate, weights), offset, candidate))
    sweep.sort(reverse=True)
    saved = table("recovery/ellashift.tsv", headed=False)
    assert [[str(offset), f"{value:.8f}", candidate] for value, offset, candidate in sweep] == saved
    top = sweep[:5]
    assert [offset for _, offset, _ in top] == [419, 420, 418, 422, 421]
    stable = sum(len(set(cells)) == 1 for cells in zip(*(candidate for _, _, candidate in top)))
    affected = []
    for row in spans:
        start, end = int(row["first"]), int(row["last"])
        variants = [candidate[start - 1:end] for _, _, candidate in top]
        if len(set(variants)) > 1:
            affected.append((row["first"], row["last"], row["status"], *variants, row["russian_or_proposal"]))
    assert affected == [tuple(row.values()) for row in table("evidence/VARIANT_SPANS.tsv")]
    stable_exact = 67 - sum(row[2] == "exact" for row in affected)
    assert (stable, stable_exact) == (726, 65)
    print(f"Unpadded fixed order {score(project(raw, rank), weights):.9f}; seam {score(projection, weights):.9f}.")
    print(f"690 offsets verified; best single-cell {top[0][1]}: {top[0][0]:.8f}; "
          f"{stable}/734 cells and {stable_exact}/67 exact spans common to the top five.")


if __name__ == "__main__":
    main()
