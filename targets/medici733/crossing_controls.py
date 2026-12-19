"""Check the v9.5 trace and compare whole signs using only opposite-face labels."""
import argparse
import csv
from collections import Counter
from itertools import product
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import Image

from inspect_signs import SCANS, OPPOSITE
from last_line import transcription


def registered(directory):
    pages = {f: Image.open(directory / file).convert("L") for f, file in SCANS.items()}
    for face, other in (("r", "v"), ("v", "r")):
        page = pages[face]
        assert page.size == (1272, 1778)
        back = pages[other].transform(page.size, Image.Transform.AFFINE, OPPOSITE[face],
                                      Image.Resampling.BILINEAR)
        yield face, (np.asarray(page, np.float32), np.asarray(back, np.float32))


def trace_test(row, pages):
    front, back = pages[row[0]]
    x = int(row[3]) + np.array([4, 3, 3, 2, 1, 1, 0, 0])
    y = int(row[4]) + np.arange(12, 20)
    return all(np.count_nonzero(back[y+j, x+i] > front[y, x]) >= 7
               for i, j in product(range(-2, 3), repeat=2))


def compare(rows, pages, weight, height=52):
    def dark(image):
        return cv.GaussianBlur(image, (0, 0), 7) - image

    images = {f: cv.GaussianBlur(np.maximum(dark(a)-weight*dark(b)-10, 0), (0, 0), 1.4)
              for f, (a, b) in pages.items()}

    def patches(dx, dy):
        crops = [cv.getRectSubPix(images[r[0]], (32, height), (int(r[3])+dx, int(r[4])+dy))
                 for r in rows]
        mat = np.stack(crops)[:, ::2, ::2].reshape(len(rows), -1)
        mat -= mat.mean(axis=1, keepdims=True)
        return mat / np.maximum(1, np.linalg.norm(mat, axis=1, keepdims=True))

    query = patches(0, 0)
    scores = np.full((len(rows), len(rows)), -1, dtype=np.float32)
    for dx, dy in product(range(-4, 5, 2), range(-8, 9, 2)):
        np.maximum(scores, query @ patches(dx, dy).T, out=scores)
    return (scores + scores.T)/2


def evaluate(rows, scores, trace):
    family = "r17.5"
    labels = np.array([r[5] for r in rows])
    faces = np.array([r[0] for r in rows])
    counts = Counter()
    hits = set()
    for i, row in enumerate(rows):
        eligible = np.flatnonzero((faces != row[0]) & (labels != "?"))
        top = eligible[np.argsort(-scores[i, eligible])[:3]]
        nearest = labels[top[0]] == family
        vote = np.count_nonzero(labels[top] == family) >= 2
        if nearest:
            hits.add(row[2])
        if row[5] == "?":
            if nearest or vote or row[2] == "r13.18":
                print(row[2], int(trace[i]), [rows[j][2] for j in top], list(map(str, labels[top])))
            continue
        truth = row[5] == family
        for name, passed in (("total", True), ("trace", trace[i]), ("nearest", nearest),
                             ("vote", vote), ("both", nearest and vote),
                             ("all", trace[i] and nearest and vote)):
            if passed:
                counts[name, truth] += 1
    for name in ("total", "trace", "nearest", "vote", "both", "all"):
        print(name, counts[name, True], counts[name, False])


    return hits


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path, help="new headerless TSV including both provisional crossings")
    args = parser.parse_args()
    pages = dict(registered(args.scans))
    rows = [r for r in transcription() if r[2] != "v9.5"]
    trace = [trace_test(r, pages) for r in rows]
    trials = []
    for weight in (0, .4, .62, .8):
        print("reverse weight", weight)
        trials.append(evaluate(rows, compare(rows, pages, weight), trace))
    common = set.intersection(*trials)
    print("nearest at all four weights", Counter(r[5] for r in rows if r[2] in common))
    print("inspect", sorted(r[2] for r in rows if r[2] in common and r[5] != "r17.5"))

    if args.trial:
        from crossing_trace import trial
        assert {r[2] for r in rows if r[2] in common and r[5] == "?"} == {"r6.7"}
        with args.trial.open("x", encoding="utf8", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            for row in trial(list(transcription())):
                if row[2] == "r6.7":
                    row = (*row[:5], "r17.5", "crossed_seven", "none", *row[8:10],
                           "Trial only, see crossing_controls.py")
                writer.writerow(row)
