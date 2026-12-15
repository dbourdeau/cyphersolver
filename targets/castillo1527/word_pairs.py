"""Exact segmentation with interpolated counts for adjacent Spanish words."""
from collections import Counter, defaultdict
from math import log
from pathlib import Path
import re
import sys

from word_paths import matches, normalize, test, vocabulary


def model(files, weight):
    counts = Counter()
    before, after = defaultdict(dict), defaultdict(dict)
    pairs = Counter()
    for path in files:
        tokens = re.findall("[a-z]+", normalize(path.read_text(encoding="utf8")))
        counts.update(tokens)
        pairs.update(zip(tokens, tokens[1:]))
    total = sum(counts.values())
    for (a,b), n in pairs.items():
        # Additional score over the common discounted unigram transition.
        bonus = log(1 + weight*n*total / ((1-weight)*counts[a]*counts[b]))
        before[b][a] = after[a][b] = bonus
    return before, after, log(1-weight)


def extend(previous, best, bonuses):
    # A bonus is nonnegative. Only observed pairs can improve the baseline.
    for w in (previous if len(previous) < len(bonuses) else bonuses):
        if w in previous and w in bonuses:
            best = max(best, previous[w] + bonuses[w])
    return best


def paired(mask, root, penalty, data):
    before, after, discount = data
    # At each boundary, group prefix scores by last word, suffixes by first.
    left = [dict() for _ in range(len(mask)+1)]
    for i, c in enumerate(mask):
        best = max(left[i].values(), default=0)
        choices = dict(matches(root, mask, i))
        choices.setdefault(c, penalty)
        for word, score in choices.items():
            left[i+len(word)][word] = (score + (discount if i else 0)
                                       + extend(left[i], best, before.get(word, {})))
    right = [dict() for _ in left]
    optimum = max(left[-1].values())
    for end in range(len(mask), 0, -1):
        best = max(right[end].values(), default=0)
        for word, score in left[end].items():
            start = end - len(word)
            tail = extend(right[end], best, after.get(word, {}))
            yield start, word, score + tail - optimum
            node = root
            for c in word:
                node = node.get(c, {})
            right[start][word] = node.get("", (word, penalty))[1] + tail + (discount if start else 0)
    assert abs(max(right[0].values()) - optimum) < 1e-7


if __name__ == "__main__":
    files = [Path(p) for p in sys.argv[2:]]
    root, penalty = vocabulary(files, int(sys.argv[1]))
    for weight in (0.25, 0.5, 0.75):
        print("weight", weight)
        data = model(files, weight)
        for omit in ({"24"}, {"24","V"}, {"oHash","kinkTwo"}):
            test(root, penalty, omit, lambda *args: paired(*args, data))
