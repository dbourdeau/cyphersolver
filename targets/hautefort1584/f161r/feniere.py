"""Check the three disputed signs of feniere on BnF fr. 15567, 161r."""
from itertools import product
import json
import sys

from PIL import Image

from check import BASE, read, signs

# Half scale, relative to (2500,392). Order within each label follows the text.
CENTRES = {
    "Q": [(280,49), (465,49), (269,135), (1124,131), (1085,220), (1248,222)],
    "q": [(974,48), (1274,38)],
    "L": [(328,128), (1006,126), (1423,123), (465,211), (1146,215)],
    "8": [(727,41), (1365,31), (190,128), (882,125), (1230,116),
          (140,206), (669,207), (1338,205)],
}


def measure(page, label, x, y, threshold, width):
    if label in {"Q", "q"}:
        return max(sum(page.getpixel((x+i, y+j)) < threshold for i in range(-15, 16))
                   for j in range(22, 35))
    return next(i for i in range(-width, 25)
                if any(page.getpixel((x+i, y+j)) < threshold for j in range(7, 21)))


def main(path):
    rows = read("f161r")
    first = signs(rows, 3)[15:22]
    second = signs(read("f208v"), 10)[4:11]
    key1 = json.loads((BASE / "key_hand1_v3.json").read_text())
    key2 = json.loads((BASE / "key_hand2.json").read_text())
    assert "".join(key1[s] for s in first) == "feniere"
    assert second[0] == "bowl" and "".join(key2[s] for s in second[1:]) == "eniere"
    print(first, second)
    with Image.open(path) as image:
        assert image.size == (4395, 3440)
        page = image.convert("L").crop((2500, 392, 4100, 700))
    assert signs(rows, 2)[26] == "8"  # touches the dark edge
    for label, centres in CENTRES.items():
        sites = [(n, i) for n in range(1, 4) for i, sign in enumerate(signs(rows, n), 1)
                 if sign == label and (n, i) != (2, 27)]
        for (n, i), (x, y) in zip(sites, centres, strict=True):
            for width in ((25, 32) if label in {"L", "8"} else (25,)):
                values = [measure(page, label, x+dx, y+dy, t, width)
                          for dx, dy, t in product(range(-2, 3), range(-2, 3), (170, 180, 190))]
                print(label, width, f"{n}.{i}", min(values), max(values))


if __name__ == "__main__":
    main(sys.argv[1])
