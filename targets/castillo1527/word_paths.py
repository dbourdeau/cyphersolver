"""Recover word divisions with no fixed value for the tested signs."""
from collections import Counter
from math import log
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def vocabulary(paths, minimum):
    counts = Counter()
    for path in paths:
        counts.update(re.findall("[a-z]+", normalize(path.read_text(encoding="utf8"))))
    total = sum(counts.values())
    root = {}
    for word, n in counts.items():
        if n < minimum:
            continue
        node = root
        for letter in word:
            node = node.setdefault(letter, {})
        node[""] = (word, log(n / total))
    return root, -log(total)


def matches(node, mask, i):
    if "" in node:
        yield node[""]
    if i == len(mask):
        return
    if mask[i] == "?":
        for letter, child in node.items():
            if letter:
                yield from matches(child, mask, i+1)
    elif mask[i] in node:
        yield from matches(node[mask[i]], mask, i+1)


def paths(mask, root, penalty):
    edges = [list(matches(root, mask, i)) + [(c, penalty)] for i, c in enumerate(mask)]
    left = [float("-inf")] * (len(mask)+1)
    right = left.copy()
    left[0] = right[-1] = 0
    for i, choices in enumerate(edges):
        for w, score in choices:
            j = i+len(w)
            left[j] = max(left[j], left[i]+score)
    for i in reversed(range(len(mask))):
        right[i] = max(score+right[i+len(w)] for w, score in edges[i])
    for i, choices in enumerate(edges):
        for w, score in choices:
            yield i, w, left[i]+score+right[i+len(w)]-right[0]


def test(root, penalty, omit, search=paths):
    print("withheld", *sorted(omit))
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    train, stops = [], set()
    for w in rows("word_alignment.tsv"):
        a, b = int(w["first"])-1, int(w["last"])
        if w["status"].startswith("clear") or w["status"] == "mark":
            stops.update(range(a, b))
        if omit.isdisjoint(signs[a:b]):
            train.append(w)
    mask = list(pattern_at(signs, sign_evidence(signs, train), 1, len(signs))[0])
    for i in stops:
        mask[i] = "|"
    options = {i: {} for i, s in enumerate(signs) if s in omit}
    for start, word, score in search("".join(mask), root, penalty):
        for j, c in enumerate(word, start):
            if j in options:
                by_letter = options[j]
                by_letter[c] = max(by_letter.get(c, (float("-inf"),)), (score, word, start+1))
    controls = {}
    for w in rows("word_alignment.tsv"):
        if w["status"] == "read":
            for i, c in enumerate(normalize(w["reading"]), int(w["first"])-1):
                if i in options:
                    controls[i] = c
    hits = Counter()
    totals = Counter(signs[i] for i in controls)
    for i, candidates in options.items():
        assert mask[i] == "?"
        best = sorted(candidates.items(), key=lambda item: -item[1][0])
        if i in controls and best[0][0] == controls[i] and (
                len(best) == 1 or best[0][1][0] > best[1][1][0] + 1e-8):
            hits[signs[i]] += 1
        print(i+1, signs[i], *(f"{c}/{w}@{start} {s:.2f}" for c,(s,w,start) in best[:2]))

    for label in sorted(totals):
        print("controls", label, hits[label], totals[label])


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("usage: python word_paths.py minimum_count text1 [text2 ...]")
    root, penalty = vocabulary([Path(p) for p in sys.argv[2:]], int(sys.argv[1]))
    test(root, penalty, {"24"})
    test(root, penalty, {"24", "V"})
    test(root, penalty, {"oHash", "kinkTwo"})
