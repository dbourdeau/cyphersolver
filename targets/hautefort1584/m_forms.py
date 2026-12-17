"""Check the m and e forms in the six lines surrounding mieulx on 208v."""

from itertools import product
from statistics import median
import sys
from code_context import streams, KEYS

# Half-size Gallica view 217. One centre per sign, lines 4 through 9.
pts = [
    (779, 1230),
    (1530, 1253),
    (1632, 1249),
    (767, 1304),
    (1030, 1307),
    (1859, 1325),
    (1985, 1320),
    (1115, 1393),
    (1192, 1392),
    (1360, 1401),
    (1744, 1400),
    (857, 1468),
    (916, 1470),
    (1198, 1470),
    (1502, 1473),
    (1897, 1479),
    (991, 1553),
    (1035, 1555),
    (1125, 1555),
    (1479, 1556),
    (1884, 1552),
    (913, 1628),
    (1247, 1632),
    (1699, 1640),
    (1981, 1625),
    (2028, 1625),
]


def audit():
    data = [(loc, sign) for hand, loc, sign in streams() if hand == 1]
    controls = [
        (loc, sign)
        for loc, sign in data
        if loc[0] == "f208v" and 4 <= int(loc[1]) <= 9 and sign in ("gamma", "D", "8")
    ]
    places, signs = zip(*data)
    for p, l, k, n in [
        ("f208v", "05", 27, 9),
        ("f209r", "01", 14, 9),
        ("f208v", "06", 10, 6),
        ("f207v", "23", 28, 6),
        ("f208v", "08", 1, 15),
    ]:
        i = places.index((p, l, k))
        run = signs[i : i + n]
        print(
            p,
            l,
            k,
            " ".join(run),
            "".join("[m]" if s == "gamma" else KEYS[1].get(s, "?") for s in run),
        )
    return list(zip(controls, pts, strict=True))


def tip(page, x, y, cutoff):
    import cv2

    # Anchor to the right edge of the heavy curve in the central band.
    r = max(
        [
            u
            for u in range(x - 7, x + 19)
            for v in range(y - 2, y + 7)
            if page[v, u] < 100
        ]
        or [x]
    )
    patch = page[y - 26 : y, r + 3 : r + 24]
    stats = cv2.connectedComponentsWithStats(
        (patch < cutoff).astype("uint8"), connectivity=8
    )[2][1:]
    return max(
        [
            int(n)
            for left, top, w, h, n in stats
            if left and top and left + w < 21 and top + h < 26
        ]
        or [0]
    )


def compare(path, controls, panel=None):
    from PIL import Image, ImageDraw
    import numpy as np

    image = Image.open(path).convert("L")
    if image.size != (4822, 3403):
        raise ValueError("Expected view 217 at half size")
    page = np.array(image)
    sheet = Image.new("L", (1080, 5 * 146), 255)
    for i, (((_, line, k), s), (x, y)) in enumerate(controls):
        values = [
            tip(page, x + dx, y + dy, t)
            for dx, dy, t in product(range(-2, 3), range(-2, 3), (70, 90, 110))
        ]
        print(line, k, s, median(values), sum(v >= 5 for v in values))
        a, b = 180 * (i % 6), 146 * (i // 6)
        sheet.paste(
            image.crop((x - 35, y - 32, x + 35, y + 32)).resize((140, 128)), (a, b)
        )
        ImageDraw.Draw(sheet).text((a, b + 128), f"{line}.{k} {s}", 0)
    if panel:
        sheet.save(panel)


if __name__ == "__main__":
    controls = audit()
    if len(sys.argv) > 1:
        compare(sys.argv[1], controls, *sys.argv[2:])
