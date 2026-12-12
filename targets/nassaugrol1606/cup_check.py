"""Compare B15 with all bare cups in the sample TSV and a 1609 gap."""

from hashlib import sha256
from pathlib import Path
import sys

from PIL import Image

HASHES = {
    4: "6ef037af3d003981a157683fe481597ea16c60876179e9089f96dba2395b3b04",
    7: "3acdcd2c61e7b6784a809fb2c34c1deabe5f98561543c9da45ba6d672e207fd4",
    54: "197d3b4994962beed6e1a1521cc6d1347f331f8fbfbe88aa9f617073de4a061d",
}
# Frame and half-open crop box. The 1609 numbers refer to the numbered gloss.
CROPS = {
    "B15 gap": (4, 1377, 1101, 1387, 1111),
    "1609 33 gap": (7, 1427, 1064, 1441, 1077),
    "key 14": (54, 1603, 1241, 1640, 1265),
    "1609 25 f": (7, 1782, 926, 1792, 938),
    "1609 26 z": (7, 1889, 930, 1899, 941),
    "15 f": (4, 1506, 1030, 1516, 1041),
    "17 f": (4, 1591, 1058, 1601, 1068),
    "18 f": (4, 1617, 1134, 1628, 1146),
    "38 f": (4, 1908, 969, 1918, 982),
    "25a f": (4, 1485, 1152, 1494, 1165),
    "25b f": (4, 1494, 1152, 1503, 1165),
    "26 f": (4, 1877, 1172, 1886, 1184),
    "47 f": (4, 1545, 833, 1554, 845),
    "59 f": (4, 1327, 1073, 1338, 1084),
    "71 f": (4, 1738, 1492, 1747, 1504),
}


def main(folder):
    frames = {}
    for n, digest in HASHES.items():
        path = folder / ("c667" if n == 54 else "s995") / f"{n:05d}.jpg"
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(path)
        frames[n] = Image.open(path).convert("L")
    print("sample | 155 135 115 95 | weakest interior column")
    for name, (frame, *coords) in CROPS.items():
        im = frames[frame].crop(coords)
        sizes = []
        for level in (155, 135, 115, 95):
            left, top, right, bottom = im.point(lambda v: 255 if v < level else 0).getbbox()
            sizes.append(f"{right-left}x{bottom-top}")
        # Use the inner columns of the darkest bounding box. A column
        # without dark ink rules out a continuous dark path across the cup.
        weakest = max(min(im.getpixel((x, y)) for y in range(im.height))
                      for x in range(left + 1, right - 1))
        print(name, "|", *sizes, "|", weakest)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
