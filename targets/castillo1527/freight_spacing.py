"""Does spacing distinguish word boundaries on the lines around positions 150–152?"""

from statistics import median
import sys

from PIL import Image, ImageDraw

from replay import rows

# Approximate y at each end, then x centres on the upright Mena plate.
# Each numeral pair is one sign. Two blocks straddle the disputed capacity.
# fmt: off
LINES = {
    7: (782, 774, [355,390,441,490,525,564,609,656,696,737,781,824,875,916,956]),
    8: (817, 812, [364,397,450,482,518,554,592,630,669,705,735,774,810,840,862,892,923,953]),
    9: (854, 847, [359,391,417,455,486,520,567,627,665,700,742,785,827,859,890,916,952]),
    10: (888, 887, [372,416,444,486,531,564,608,643,677,710,731,761,794,842,890,924,953]),
    13: (992, 999, [365,401,442,489,524,574,641,690,731,774,810,842,887,932,960]),
    14: (1032, 1043, [358,395,431,482,530,579,619,673,726,767,797,824,856,893,937,976]),
    15: (1072, 1072, [370,406,441,486,541,604,646,685,731,771,803,831,866,910,953]),
    16: (1103, 1115, [359,403,446,495,535,578,630,667,703,757,814,856,886,910,953]),
}


# Corresponding first and last centres in the catalogue image.
COLOR = {
    7: (92,323,507,322), 8: (97,349,507,349),
    9: (94,374,506,371), 10: (102,400,506,401),
    13: (98,473,517,478), 14: (94,501,514,508),
    15: (100,527,507,529), 16: (95,548,510,558),
}


# fmt: on
def groups(color=False):
    labels = {}
    for row in rows("word_alignment.tsv"):
        if row["status"] == "read":
            for i in range(int(row["first"]), int(row["last"]) + 1):
                labels[i] = row["first"]
    pos = 1
    for row in rows("decipherment.tsv"):
        signs = row["reviewed_groups"].split()
        line = int(row["folio_line"].split(".")[1])
        if row["folio_line"].startswith("179r") and line in LINES:
            left, right, xs = LINES[line]
            assert len(xs) == len(signs)
            if color:
                lo, left, hi, right = COLOR[line]
                xs = [round(lo + (hi - lo) * (x - xs[0]) / (xs[-1] - xs[0])) for x in xs]
            points = [(x, round(left + (right - left) * (x - xs[0]) / (xs[-1] - xs[0]))) for x in xs]
            for j, ((x, y), (u, v)) in enumerate(zip(points, points[1:])):
                p = pos + j
                split = labels[p] != labels[p + 1] if p in labels and p + 1 in labels else None
                yield line, p, split, x, u, round((y + v) / 2)
        pos += len(signs)


def gap(im, x, u, y, radius, cutoff):
    longest = run = 0
    for col in range(x, u):
        if any(im[col, row] < cutoff for row in range(y - radius, y + radius + 1)):
            run = 0
        else:
            run += 1
            longest = max(longest, run)
    return longest


def compare(page, color, cutoff, panel=None):
    pixels = page.load()
    if panel:
        out = Image.new("RGB", (2 * page.width, 100 * len(LINES)), "white")
        for j, line in enumerate(LINES):
            a, b = COLOR[line][1::2] if color else LINES[line][:2]
            top = (a + b) // 2 - 22
            tile = page.crop((0, top, page.width, top + 44))
            out.paste(tile.resize((2 * page.width, 88)), (0, 100 * j))
            draw = ImageDraw.Draw(out)
            xs = sorted({t for row, _, _, x, u, _ in groups(color) if row == line for t in (x, u)})
            for x in xs:
                draw.line([(2 * x, 100 * j + 75), (2 * x, 100 * j + 90)], "red", 2)
        out.save(panel)
    for radius in (5, 7, 9) if color else (None, 8, 11, 14):
        data = []
        for line, p, split, x, u, y in groups(color):
            size = u - x if radius is None else gap(pixels, x, u, y, radius, cutoff)
            data.append((line, p, split, size))
        targets = {p: z for _, p, _, z in data if p in (150, 151)}
        print("cutoff", cutoff, "radius", radius, "targets", targets)
        pairs = {p: (line, split, size) for line, p, split, size in data}
        trials = {}
        for p, (line, first, a) in pairs.items():
            if first is None or p + 1 not in pairs:
                continue
            next_line, second, b = pairs[p + 1]
            if line == next_line and second is not None and first != second:
                trials[p] = (first, b - a)
        for first in (True, False):
            delta = [d for f, d in trials.values() if f == first]
            print(
                "break",
                1 if first else 2,
                "earlier/tie/later",
                sum(d < 0 for d in delta),
                delta.count(0),
                sum(d > 0 for d in delta),
            )
        if (cutoff, radius) in ((128, 11), (150, 7)):
            reference = trials
        for block in (0, 1, 2):
            subset = [r for r in data if block == 0 or (1 if r[0] <= 10 else 2) == block]
            a, b = ([z for _, _, s, z in subset if s is flag] for flag in (False, True))
            wins = sum((y > x) + 0.5 * (y == x) for x in a for y in b)
            print(
                block,
                len(a),
                len(b),
                median(a),
                median(b),
                round(wins / (len(a) * len(b)), 3),
                "at least as wide as larger",
                [sum(z >= max(targets.values()) for z in sample) for sample in (a, b)],
            )

    if cutoff in (128, 150):
        return reference


def common(first, second):
    assert first.keys() == second.keys()
    for side in (True, False):
        values = [(p, a, second[p][1]) for p, (early, a) in first.items() if early == side]
        print(
            "break",
            1 if side else 2,
            "both earlier",
            sum(a < 0 and b < 0 for _, a, b in values),
            "both later",
            sum(a > 0 and b > 0 for _, a, b in values),
        )
        print("both later by at least 3 pixels", [(p, a, b) for p, a, b in values if min(a, b) >= 3])


if __name__ == "__main__":
    paper = Image.open(sys.argv[1]).convert("L").transpose(Image.Transpose.ROTATE_90)
    color = Image.open(sys.argv[2]).convert("L")
    assert paper.size == (1100, 1700) and color.size == (566, 796)
    prefix = sys.argv[3] if len(sys.argv) > 3 else None
    first = compare(paper, False, 128, prefix and prefix + "-paper.png")
    for level in (120, 150, 180):
        second = compare(color, True, level, prefix and level == 150 and prefix + "-color.png")
        if level == 150:
            common(first, second)
