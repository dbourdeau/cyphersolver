"""Search from 457 or 460, varying the status of 465, then check the next two words."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize
from founder_words import masks, errors


def search(paths):
    assert [p.stem for p in paths] == [f"{i:02}" for i in range(1, 18)]
    tests = list(masks())
    assert all(left[2:5] == "epo" for _, _, (left, _, _) in tests)
    matches = defaultdict(list)
    totals = Counter()
    for path in paths:
        for page, raw in enumerate(path.read_text().split("\f"), 1):
            text = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", normalize(raw))
            words = re.findall("[a-z]+", text)
            ends = {0: 0}
            pos = 0
            for i, word in enumerate(words, 1):
                pos += len(word)
                ends[pos] = i
            joined = "".join(words)
            for start, i in ends.items():
                for length in (5, 6, 8, 9):
                    j = ends.get(start + length)
                    if j is None:
                        continue
                    totals[length] += 1
                    # All four masks have the same e, p, o at positions 3–5.
                    offset = 3 if length <= 6 else 0
                    fixed = "po" if offset else "epo"
                    if not joined.startswith(fixed, start if offset else start + 2):
                        continue
                    for field, face, (left, surname, _) in tests:
                        if errors(left[offset:], joined[start:start+8-offset]):
                            continue
                        phrase = " ".join(words[i:j])
                        tail = words[j:j+2]
                        cost = None
                        if len(tail) == 2 and len(tail[1]) == len(surname):
                            cost = len(errors(surname, tail[1]))
                        matches[field, face, length].append(
                            (phrase, tuple(tail), cost, path.stem, page))
    print("All whole-word windows", totals)
    for k, hits in sorted(matches.items()):
        print(k, len(hits), Counter(h[0] for h in hits))
        ranked = sorted((h[2], h) for h in hits if h[2] is not None)
        print("tails", len(ranked), "best", [h for c, h in ranked if c == ranked[0][0]])
        if k[2] == 5:
            other = [(cost, h) for cost, h in ranked if h[3] != "01"]
            print("without I", len(other), [h for cost, h in other if cost == other[0][0]])
            print("costs by phrase", {phrase: min(cost for cost, h in ranked if h[0] == phrase)
                                       for phrase in sorted({h[0] for _, h in ranked})})
        if k[2] >= 8 and k[:2] == ("reviewed_groups", "179r"):
            for phrase in sorted(set(h[0] for h in hits)):
                group = [h for h in hits if h[0] == phrase]
                print(phrase, Counter(h[1][:1] for h in group))
                if len(group) <= 10:
                    print(group)


if __name__ == "__main__":
    search(list(map(Path, sys.argv[1:])))
