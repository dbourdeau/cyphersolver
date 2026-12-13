"""Replay the cold reader's fixed-key offset diagnostics from a rebuilt table."""

from array import array
from hashlib import sha256
import json
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

from refit import objective
from replay import decode, expand


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 -IB recovery/fixed_offsets.py /path/to/marginal.bin")
    data = Path(sys.argv[1]).read_bytes()
    digest = (HERE / "model-hash.txt").read_text().split()[0]
    assert sha256(data).hexdigest() == digest
    table = array("f")
    table.frombytes(data)
    if sys.byteorder != "little":
        table.byteswap()
    assert len(table) == 27**4
    layout = json.loads((HERE.parent / "key.json").read_text())
    key = layout["wire_block_for_each_plain_column_zero_based"]
    raw = (HERE.parent / "ciphertext.txt").read_text().strip()
    base_offsets = layout["mask_blocks_after_padded_input_slots"]

    def project(pad, offsets):
        plain = decode(expand(raw, pad, offsets), key)
        return objective(plain, table), plain

    print("test", "position", "score", sep="\t")
    print("no added slots, reused key", "-", f"{project(None, [])[0]:.8f}", sep="\t")
    for pad in range(5):
        value, _ = project(pad, base_offsets)
        print("single SVSP-adjacent pad", pad + 500, f"{value:.8f}", sep="\t")
    for moving in (0, 2):
        trials = []
        for point in range(len(raw) + 2):
            offsets = base_offsets.copy()
            offsets[moving] = point
            value, plain = project(4, offsets)
            trials.append((value, point, plain))
        top = sorted(trials, reverse=True)[:5]
        print("fixed-key moving band", moving, sep="\t")
        for value, point, _ in top:
            print("trial", point, f"{value:.8f}", sep="\t")
        stable = sum(len(set(column)) == 1 for column in zip(*(row[2] for row in top)))
        print("shared literal positions in top five", moving, stable, sep="\t")


if __name__ == "__main__":
    main()
