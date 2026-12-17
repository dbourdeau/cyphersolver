"""Verify the comparison scans and extract the printed numbers and legend.

Usage: python3 check_prints.py /path/to/16671.jpg /path/to/16672.jpg
The two public BnF scans are linked in NOTES.md. Requires Pillow.
No Item 1040 data is input or measured.
"""
import csv
from hashlib import sha256
from pathlib import Path
import argparse

from PIL import Image

HERE = Path(__file__).resolve().parent
SCANS = {
    "16671": ("645e95a32c8a1e0bc88e8d0957dfbf47f5b4f32eccc607d59d3b07d61c01692e", (7984, 6384)),
    "16672": ("f849a43aeedef00a13184d6b3517b4b1b6d765caf23fb009f024a047b0b9ac4c", (5424, 4152)),
}


def verify(path, ref):
    digest, size = SCANS[ref]
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"De Vinck {ref}: different file, check the scan and coordinates.")
    with Image.open(path) as im:
        if im.size != size:
            raise SystemExit(f"De Vinck {ref}: unexpected dimensions {im.size}")
        im.verify()
    print(f"De Vinck {ref}: verified {size[0]} × {size[1]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("colour", type=Path)
    parser.add_argument("outline", type=Path)
    parser.add_argument("--out", type=Path, default=HERE / "work" / "checks")
    args = parser.parse_args()
    verify(args.colour, "16671")
    verify(args.outline, "16672")
    with (HERE / "sitters.tsv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src, delimiter="\t"))
    if [int(r["no"]) for r in rows] != list(range(1, 10)):
        raise SystemExit("Expected entries 1–9 in column order")
    args.out.mkdir(parents=True, exist_ok=True)
    with Image.open(args.outline) as im:
        for i, row in enumerate(rows):
            col, line = divmod(i, 3)
            if (row["folio"], int(row["column"]), int(row["line"])) != ("23", col + 1, line + 1):
                raise SystemExit(f"Check folio or legend position for {i + 1}")
            x, y = int(row["numeral_x"]), int(row["numeral_y"])
            im.crop((x - 45, y - 48, x + 45, y + 48)).save(args.out / f"number-{i + 1}.png")
            # Leave the printer's wording, including abbreviations, visible.
            left = (885, 2110, 3305)[col]
            top = (3224, 3206, 3186)[col] + 94 * line
            im.crop((left, top, left + 1290, top + 98)).save(args.out / f"legend-{i + 1}.png")
    print(f"Compare the nine pairs in {args.out} against sitters.tsv by eye.")


if __name__ == "__main__":
    main()
