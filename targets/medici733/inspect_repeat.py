"""Render the six comparisons from the original color scans at twice native size."""

import argparse
import csv
from pathlib import Path

from PIL import Image, ImageDraw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path, help="directory containing the archive JPEGs")
    parser.add_argument("output", type=Path, help="output contact sheet, e.g. repeat.png")
    args = parser.parse_args()
    tables = Path(__file__).resolve().parent
    faces = {"r": "A0001669", "v": "A0001670"}
    with (tables / "cipher-lines.tsv").open() as handle:
        centers = {(row["face"], row["row"]): int(row["approximate_centery_px"])
                   for row in csv.DictReader(handle, delimiter="\t")}
    with (tables / "repeats.tsv").open() as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    sheet = Image.new("RGB", (770, 170 * len(rows)), "white")
    draw = ImageDraw.Draw(sheet)
    for index, row in enumerate(rows):
        name = faces[row["face"]]
        xs = list(map(int, row["x_centers"].split()))
        y = centers[name, row["line"]]
        left, right = xs[0] - 76, xs[-1] + 45
        top = index * 170
        with Image.open(args.scans / (name + ".jpg")) as scan:
            if scan.size != (1272, 1778):
                raise ValueError(f"{name}: expected the 1272 x 1778 archive image")
            strip = scan.crop((left, y - 32, right, y + 33))
        sheet.paste(strip.resize((strip.width * 2, strip.height * 2)), (0, top + 16))
        draw.text((0, top), f"741{row['face']}  cipher line {row['line']}   ({name})", fill="black")
        for x in xs:
            tick = 2 * (x - left)
            draw.line((tick, top + 147, tick, top + 151), fill="black")
            draw.text((tick - 9, top + 152), str(x), fill="black")
    sheet.save(args.output)


if __name__ == "__main__":
    main()
