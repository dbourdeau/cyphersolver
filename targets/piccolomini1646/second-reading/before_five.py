"""Compare l and t before 5 or S in Vlnas B21 and B22. Run with the image directory."""
import csv
import re
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from after_d import DIGEST
from check_frame import ROOT, dec_word, load_key

HASHES = {24874: DIGEST, 24876: "3202240db2f9196c4603db0b1eb659c941f445374ef233456a3788680a154a2f"}
# Manual approximate lower-left end of each stem in reading order, rotated clockwise.
FEET = {
    24874: [(567, 441), (917, 624), (330, 807), (444, 806), (1216, 792),
            (1274, 793), (550, 941), (387, 1007), (589, 1008), (759, 1002),
            (203, 1216), (581, 1457), (724, 1542)],
    24876: [(1010, 1144), (390, 1223), (753, 1579), (1380, 1683)],
}
TARGET = 9


def inputs(folder):
    pages, sites = {}, []
    for frame, digest in HASHES.items():
        path = folder / f"{frame}.jpg"
        assert sha256(path.read_bytes()).hexdigest() == digest
        pages[frame] = Image.open(path).transpose(Image.Transpose.ROTATE_270).convert("L")
        with Path(__file__).with_name(f"frame-{frame}.tsv").open(encoding="utf8") as src:
            pairs = [(r["line"], match[0]) for r in csv.DictReader(src, delimiter="\t")
                     for match in re.finditer("[lt][5S]", r["signs"])]
        for (line, pair), (x, y) in zip(pairs, FEET[frame], strict=True):
            sites.append((frame, line, pair, x, y))
    assert sites[TARGET] == (24874, "L12", "l5", 759, 1002)
    return pages, sites


def sheet(pages, sites, path):
    out = Image.new("RGB", (900, 750), "white")
    draw = ImageDraw.Draw(out)
    for i, (frame, line, pair, x, y) in enumerate(sites):
        col, row = i % 4 * 225, i // 4 * 150
        out.paste(pages[frame].crop((x-15, y-50, x+60, y+10)).resize((150, 120)), (col, row))
        draw.text((col, row+121), f"{i}: {frame} {line} {pair} ({x},{y})", fill="black")
    out.save(path)


def compare(pixels, sites, top, right, shift=3):
    patches = []
    for frame, _, _, x, y in sites:
        region = pixels[frame][y-top-shift:y+5+shift, x-6-shift:x+right+shift]
        windows = np.lib.stride_tricks.sliding_window_view(region, (top+5, right+6))
        flat = windows.reshape((2*shift+1)**2, -1)
        centered = flat - flat.mean(axis=1, keepdims=True)
        patches.append(centered / np.linalg.norm(centered, axis=1, keepdims=True))
    stack = np.stack(patches)
    scores = (stack[:, len(stack[0])//2] @ stack.transpose(0, 2, 1)).max(axis=2).T
    scores = (scores + scores.T) / 2
    np.fill_diagonal(scores, -np.inf)
    return scores


def main(folder, output=None):
    pages, sites = inputs(folder)
    if output:
        sheet(pages, sites, output)
    pixels = {frame: np.asarray(page, float) for frame, page in pages.items()}
    train = [i for i, s in enumerate(sites) if s[0] == 24874 and i != TARGET]
    test = [i for i, s in enumerate(sites) if s[0] == 24876]
    reduced = [i for i in train if sites[i][1] not in {"L09", "L12"}]
    for right in (28, 20, 36):
        for top in (15, 20, 25, 30, 35):
            scores = compare(pixels, sites, top, right)

            def nearest(i, pool):
                return max(pool, key=lambda j: scores[i, j])

            def errors(group, pool):
                return [i for i in group if sites[i][2][0] != sites[nearest(i, pool)][2][0]]

            ranking = sorted(train, key=lambda j: scores[TARGET, j], reverse=True)
            print("right/top", right, top, "errors", errors(train, train), errors(test, train),
                  "top three", [(i, round(float(scores[TARGET, i]), 3)) for i in ranking[:3]],
                  "reduced", nearest(TARGET, reduced), errors(reduced, reduced), errors(test, reduced))
    frame, line, pair, x, y = sites[TARGET]
    for top in (15, 20, 25, 30, 35):
        votes = Counter()
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                moved = sites.copy()
                moved[TARGET] = (frame, line, pair, x+dx, y+dy)
                matrix = compare(pixels, moved, top, 28)
                for name, pool in [("full", train), ("reduced", reduced)]:
                    j = max(pool, key=lambda index: matrix[TARGET, index])
                    votes[name, sites[j][2][0]] += 1
        print("target shifts", top, sorted(votes.items()))

    key = load_key(ROOT / "key_frozen.tsv")
    with Path(__file__).with_name("frame-24874.tsv").open(encoding="utf8") as f:
        word = next(r for r in csv.DictReader(f, delimiter="\t") if r["line"] == "L12")["signs"].split()[1]
    assert word.endswith("l5")
    for candidate in (word, word[:-2] + "t5"):
        print(candidate, dec_word(candidate, key))
    print("control counts", Counter(sites[i][2][0] for i in train))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
