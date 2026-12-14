"""Test the unchanged physical stencil against controls on cold groups."""
import argparse
from pathlib import Path
import random
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("packet_copy", type=Path)
parser.add_argument("cold_grid", type=Path)
args = parser.parse_args()
sys.path.insert(0, str(args.packet_copy.resolve()))

from continuation import run
from transfer import MASK_SEED, ORDER_SEED, Polish, load_mask, sample_masks, validate_mask

rows = [line.split() for line in args.cold_grid.read_text().splitlines()]
model = Polish()
mask = load_mask()
alternative_masks = list(sample_masks(199, MASK_SEED, validate_mask(mask)))
print("rows\tactual\tshuffle_max\tshuffle_ge_of_999\talternative_max\talternative_ge_of_199")
for start, stop, seed_offset in ((0, 6, 1), (6, 14, 2), (14, 20, 3), (0, 20, 4)):
    tranche = rows[start:stop]
    actual, _ = run(model, tranche, mask, start)
    rng = random.Random(ORDER_SEED + seed_offset)
    shuffled = [
        run(model, [rng.sample(row, len(row)) for row in tranche], mask, start)[0]
        for _ in range(999)
    ]
    alternatives = [run(model, tranche, trial, start)[0] for trial in alternative_masks]
    print(f"{start + 1}–{stop}\t{actual:.8f}\t{max(shuffled):.8f}\t"
          f"{sum(x >= actual for x in shuffled)}\t{max(alternatives):.8f}\t"
          f"{sum(x >= actual for x in alternatives)}")
