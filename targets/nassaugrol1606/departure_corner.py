"""Compare the lower left of the P08 corner with local g and h signs."""

from hashlib import sha256
from pathlib import Path
from statistics import median
import sys

from PIL import Image

HASHES = {
    3: "99e21ab11ff2f29ecd2c4504981f4d81cdd1928ed5019aeecb8b15b472359eb8",
    4: "6ef037af3d003981a157683fe481597ea16c60876179e9089f96dba2395b3b04",
}

# Frame 4, then 3. Each triple gives left x, top bar y, base y.
CELLS = {
    "P05 gantzen": ((1261, 1421, 1427), (1256, 1408, 1414)),
    "P05 angelangt 1": ((1419, 1431, 1436), (1413, 1418, 1423)),
    "P05 angelangt 2": ((1467, 1432, 1438), (1462, 1419, 1425)),
    "P05 alhie": ((1371, 1427, 1432), (1365, 1414, 1419)),
    "P08 vfzvbrechen": ((1821, 1497, 1503), (1816, 1486, 1492)),
    "P08 ?ie": ((1688, 1493, 1499), (1685, 1481, 1487)),
}


def measure(im, x, top, base):
    paper = median(im[i, j] for i in range(x - 3, x + 8) for j in range(top - 4, top - 1))

    def contrast(left, y):
        pixels = [im[i, j] for i in range(left, left + 3) for j in range(y - 1, y + 2)]
        return round(paper - sum(pixels) / len(pixels))

    shifts = [contrast(x + i, base + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    return contrast(x, top), contrast(x, base), min(shifts), max(shifts)


def main(folder):
    print("frame group top base min-base max-base")
    for frame in (4, 3):
        path = folder / f"{frame:05d}.jpg"
        if sha256(path.read_bytes()).hexdigest() != HASHES[frame]:
            raise ValueError(path)
        image = Image.open(path).convert("L")
        for name, coords in CELLS.items():
            print(frame, name, *measure(image.load(), *coords[4 - frame]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
