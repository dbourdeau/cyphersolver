"""Compare two possible ends of sample 77 and check the required dots."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

from assembly_words import corpora, differences, lm, read_tsv, words
from sibling_shapes import HASHES


def candidates():
    source = corpora.text(lm.registry()[0]["de-1500s"]["sources"])
    period = Counter(lm.norm(source, "early").replace("u", "v").split())
    lex = {w.replace("u", "v").replace("j", "i") for w in words}
    signs = read_tsv("frame04-samples.tsv")[76]["signs"].split()
    for run in (signs, signs + ["∪?"], signs + ["∪0"]):
        pool = sorted(w for w in period.keys() | lex if len(w) == len(run))
        for dots in (True, False):
            hits = [(w, period[w], w in lex) for w in pool if not differences(w, run, dots)]
            print(run, len(pool), "dots", dots, hits)
    print("anietz", differences("anietz", signs + ["∪?"], True))


def measure(im4, im3, x, y):
    def patch(im, dx, dy):
        return im.crop((x+dx-6, y+dy-5, x+dx+8, y+dy+8))

    reference = patch(im4, 0, 0)
    trials = []
    for dx in range(-9, -1):
        for dy in range(-17, -8):
            delta = ImageChops.difference(reference, patch(im3, dx, dy))
            trials.append((ImageStat.Stat(delta).mean[0], dx, dy))

    def darkest(im):
        return im.crop((6, 5, 9, 9)).getextrema()[0]

    best = min(trials)[0]
    near = [(dx, dy, darkest(patch(im3, dx, dy)))
            for error, dx, dy in sorted(trials) if error <= best + 1]
    print((x, y), darkest(reference), near)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--images", type=Path, help="directory with S 995 frames 3 and 4")
    args = parser.parse_args()
    candidates()
    if args.images:
        images = {}
        for n in (4, 3):
            path = args.images / f"{n:05d}.jpg"
            if sha256(path.read_bytes()).hexdigest() != HASHES[n]:
                raise ValueError(path)
            images[n] = Image.open(path).convert("L")
        for xy in [(1257, 1480), (1537, 1470), (1554, 1471), (1305, 1481), (1756, 1495)]:
            measure(images[4], images[3], *xy)
