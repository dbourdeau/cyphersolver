"""Compare the eleven groups initially labelled 86 on the two Castillo faces."""
import sys
from itertools import product

from PIL import Image

from replay import HERE, decode
from verso_collation.eight_forms import components, SIDES, CORNERS, LEVELS

# Colour catalogue (recto only), OpenEdition and rotated Mena, half-open.
BOXES = {
    "r01.9": ((297,153,321,176), (278,153,303,169), (649,540,690,567)),
    "r05.3": ((125,260,151,282), (129,241,153,263), (402,687,440,716)),
    "r08.9": ((297,331,327,355), (279,301,303,325), (650,788,694,830)),
    "r09.13": ((405,359,432,382), (373,327,400,349), (805,829,844,864)),
    "r13.7": ((269,464,310,486), (255,420,291,441), (610,980,673,1008)),
    "r15.4": ((167,513,202,538), (167,463,198,486), (461,1054,514,1086)),
    "r18.6": ((214,586,247,613), (205,530,236,554), (528,1161,579,1201)),
    "v01.8": (None, (180,45,222,68), (507,289,581,323)),
    "v08.6": (None, (141,204,162,222), (446,549,477,576)),
    "v11.10": (None, (286,252,306,270), (685,631,714,660)),
    "v13.13": (None, (334,296,366,317), (765,695,816,725)),
}


def pockets(patch, threshold):
    w, h = patch.size
    pixels = set(product(range(w), range(h)))
    ink = {xy for xy in pixels if patch.getpixel(xy) <= threshold}
    main = max(components(ink, SIDES + CORNERS), key=lambda c: (len(c), min(c)))
    return sorted(((len(c), sum(x for x, _ in c) / len(c), sum(y for _, y in c) / len(c))
                   for c in components(pixels - main, SIDES)
                   if all(0 < x < w-1 and 0 < y < h-1 for x, y in c)), reverse=True)


def stacked(areas):
    if len(areas) < 2 or areas[1][0] < 2:
        return False
    (_, x, y), (_, a, b) = areas[:2]
    return abs(x-a) < abs(y-b)


def sweep(patch):
    values = sorted(patch.getpixel(p) for p in product(*map(range, patch.size)))
    lo, hi = [values[int(len(values)*q)] for q in (.02, .80)]
    return ''.join('+' if stacked(pockets(patch, lo+(hi-lo)*q/100)) else '-' for q in LEVELS)


def main(paths):
    color, pub_r, pub_v, print_r, print_v = (Image.open(p).convert('L') for p in paths)
    images = (color, pub_r, pub_v, print_r, print_v)
    if [im.size for im in images] != [(566,796), (537,729), (530,735), (1700,1100), (1700,1100)]:
        raise ValueError("Expected colour recto, publisher recto and verso, then PDF pp. 33 and 34")
    sheets = [im.transpose(Image.Transpose.ROTATE_90) for im in images[-2:]]
    sites = [f"{row[0][3:].replace('.', '')}.{i}" for row in decode()
             for i, label in enumerate(row[1].split(), 1) if label.lstrip('?') == '86']
    if sites != list(BOXES):
        raise ValueError(f"Check the original 86 labels: {sites}")
    with (HERE / "verso_collation/reader.tsv").open(encoding="utf-8") as source:
        reader = {int(line): text.split() for line, text in (r.split("\t") for r in source)}
    for site, (a, b, box) in BOXES.items():
        v = site.startswith('v')
        line, index = map(int, site[1:].split('.'))
        independent = reader[line][index-1] if v else "-"
        sheet = sheets[v]
        areas = pockets(sheet.crop(box), 0)
        votes = sum(stacked(pockets(sheet.crop((box[0]+x, box[1]+y, box[2]+x, box[3]+y)), 0))
                    for x, y in product(range(-2, 3), repeat=2))
        print(site, sweep(color.crop(a)) if a else ' '*11, sweep((pub_v if v else pub_r).crop(b)),
              [size for size, _, _ in areas], stacked(areas), votes, independent)


if __name__ == '__main__':
    main(sys.argv[1:])
