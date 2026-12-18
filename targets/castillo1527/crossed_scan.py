"""Compare all initial qBar signs and the extra reviewed bar4low."""
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import re
import sys

from factor_scan import lexicon
from office_scan import vocabulary
from capacity_check import pattern_at, sign_evidence
from numeral_loops import holes
from replay import rows
from stem_scan import cv, np, local

JPEG = "4de102db9aa7431307e4cda0bb2bf818d6c512dfc7f3f9080949940f2c095402"
BOXES = {
    85: (0, 580, 688, 614, 713),
    168: (0, 518, 867, 547, 899),
    209: (0, 795, 939, 824, 975),
    448: (1, 809, 434, 835, 459),
    552: (1, 753, 629, 786, 657),
}
COLOR = {85: (247, 258, 271, 283), 168: (204, 382, 224, 406),
         209: (399, 435, 418, 461)}


def measure(pages, color):
    groups = {}
    for pos, (n, l, t, r, b) in BOXES.items():
        areas = holes(pages[n][t:b, l:r], 128)
        print(pos, "print", areas)
        groups[pos] = len(areas)
    for pos, (l, t, r, b) in COLOR.items():
        print(pos, "colour", [holes(color[t:b, l:r], k) for k in (140, 160, 180, 200)])
    for sigma in (0, .65, 1.1, 1.6):
        images = [cv.GaussianBlur(255-p, (0, 0), sigma) if sigma else 255-p for p in pages]
        scores = {}
        for i, j in combinations(BOXES, 2):
            pair = local(images, i, j, BOXES) + local(images, j, i, BOXES)
            scores[i, j] = scores[j, i] = float(pair.mean()/2)
        for i in BOXES:
            j = max((j for j in BOXES if i != j), key=lambda j: scores[i, j])
            print(sigma, i, "nearest", j, round(scores[i, j], 4))
    return groups


def candidates(dictionary):
    words = rows("word_alignment.tsv")
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    train = [w for w in words if not any(int(w["first"]) <= i <= int(w["last"]) for i in BOXES)]
    evidence = sign_evidence(signs, train)
    vocab = sorted(lexicon(dictionary) | set(vocabulary(None)))
    options = []
    for i in BOXES:
        a, b = next((int(w["first"]), int(w["last"])) for w in words
                    if int(w["first"]) <= i <= int(w["last"]))
        pattern = pattern_at(signs, evidence, a, b)[0]
        fits = re.compile(pattern.replace("?", ".")).fullmatch
        hits = []
        for word in vocab:
            if fits(word):
                hits.append((word[i-a], word, None))
            if i == 552 and len(word) == len(pattern)+1:
                for j in range(len(word)):
                    short = word[:j] + word[j+1:]
                    if fits(short):
                        hits.append((short[i-a], word, j+1))
        print(i, pattern, hits)
        options.append(hits)
    return list(product(*options))


def main(recto, verso, color, dictionary):
    pages = [cv.rotate(cv.imread(p, 0), cv.ROTATE_90_COUNTERCLOCKWISE) for p in (recto, verso)]
    assert all(p.shape == (1700, 1100) for p in pages)
    assert sha256(Path(color).read_bytes()).hexdigest() == JPEG
    groups = measure(pages, cv.imread(color, 0))
    options = candidates(Path(dictionary))
    print("unconstrained", len(options))
    old = [s.lstrip("?") for r in rows("decipherment.tsv") for s in r["cipher_groups"].split()]
    assert {i for i, s in enumerate(old, 1) if s == "qBar"} == set(BOXES) - {552}

    def allowed(labels):
        return [case for case in options
                if all(labels[i] != labels[j] or case[i][0] == case[j][0]
                       for i, j in combinations(range(len(labels)), 2))]

    print("original grouping", len(allowed([old[i-1] for i in BOXES])))
    selected = allowed(list(groups.values()))
    print("print", len(selected), selected)
    for k in range(1, 4):
        # Number blocks in order of first appearance to remove relabellings.
        partitions = [labels for labels in product(range(k), repeat=len(BOXES))
                      if list(dict.fromkeys(labels)) == list(range(k))]
        print(k, "blocks", len(partitions), "feasible",
              [labels for labels in partitions if allowed(labels)])


if __name__ == "__main__":
    main(*sys.argv[1:])
