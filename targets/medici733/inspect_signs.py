"""Make a side-by-side contact sheet of named signs on the target and opposite faces."""
import argparse
import csv
from pathlib import Path

from PIL import Image, ImageDraw

from sign_stream import family_index

TABLES = Path(__file__).resolve().parent
SCANS = {"r": "A0001669.jpg", "v": "A0001670.jpg"}
# Output coordinates on the chosen face -> input coordinates on the other face.
# Global registration of this pair of 1272 x 1778 archive JPEGs, including reflection.
OPPOSITE = {
    "r": (-1.00036049, -0.01122775, 1236.57600, -0.00994265, 0.99975718, 2.52474),
    "v": (-0.99952808, -0.01122517, 1236.02077, -0.00994037, 1.00013125, 9.76695),
}


def read_table(name):
    with (TABLES / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("positions", nargs="*", help="e.g. r7.28 v2.20")
    parser.add_argument("--context", action="store_true", help="include adjacent manuscript lines around each sign")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--family", help="exemplar in the latest concordance, e.g. v2.20")
    group.add_argument("--passage", help="comparison name in the passage tables")
    args = parser.parse_args()
    positions = list(args.positions)
    signs = {r["face"] + r["line"] + "." + r["position"]: r for r in read_table("signs.tsv")}
    for review in read_table("last-line-review.tsv"):
        if review["revised_x"]:
            signs[review["position"]]["x"] = review["revised_x"]
    passage_rows = []
    if args.family:
        matches = [ref for ref, exemplar in family_index(latest=True).items() if exemplar == args.family]
        if not matches:
            parser.error("unknown family: " + args.family)
        positions.extend(matches)
    if args.passage:
        comparisons = read_table("passages.tsv") + read_table("further-passages.tsv")
        spans = [r for r in comparisons if r["comparison"] == args.passage]
        if not spans:
            parser.error("unknown passage: " + args.passage)
        for s in spans:
            row = [s["face"] + s["line"] + "." + str(p)
                   for p in range(int(s["first_position"]), int(s["last_position"]) + 1)]
            row = [pos for pos in row if signs[pos]["surface"] == "candidate"]
            passage_rows.append(row)
            positions.extend(row)
    if not positions:
        parser.error("supply sign positions, --family or --passage")
    if any(pos not in signs for pos in positions):
        parser.error("unknown sign position")
    scans = {}
    for face, filename in SCANS.items():
        with Image.open(args.scans / filename) as im:
            if im.size != (1272, 1778):
                parser.error("expected the 1272 x 1778 archive scans")
            scans[face] = im.convert("RGB")
    registered = {face: scans[other].transform(scans[face].size, Image.Transform.AFFINE,
                  OPPOSITE[face], resample=Image.Resampling.BILINEAR, fillcolor="white")
                  for face, other in (("r", "v"), ("v", "r"))}
    groups = passage_rows if passage_rows and not args.positions else [
        positions[i:i + 6] for i in range(0, len(positions), 6)]
    dx, above, below = (72, 85, 85) if args.context else (28, 39, 44)
    width, height = 2 * (2 * dx + 1), 2 * (above + below)
    cell_width, cell_height = width + 12, 2 * height + 24
    sheet = Image.new("RGB", (cell_width * max(map(len, groups)), 24 + cell_height * len(groups)), "white")
    draw = ImageDraw.Draw(sheet)
    draw.text((1, 1), "Upper image shows original. Lower image shows aligned reverse.", fill="black")
    cells = [(i, j, pos) for i, group in enumerate(groups) for j, pos in enumerate(group)]
    for row, col, pos in cells:
        r = signs[pos]
        face, x, y = r["face"], int(r["x"]), int(r["y"])
        left, top = cell_width * col, 24 + cell_height * row
        draw.text((left, top), f"{pos} (x{x})", fill="black")
        box = (x - dx, y - above, x + dx + 1, y + below)
        for j, source in enumerate((scans[face], registered[face])):
            thumb = source.crop(box).resize((width, height))
            sheet.paste(thumb, (left, top + 17 + (height + 1) * j))
    sheet.save(args.output)


if __name__ == "__main__":
    main()
