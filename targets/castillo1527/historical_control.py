"""Second test in lexical_protocol.md. Supply the directory of ID.txt files."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from lexical_control import normalize, report, trials
from replay import rows


def left_trials(tests):
    words = rows("word_alignment.tsv")
    before = {int(w["first"]): normalize(p["reading"])
              for p, w in zip(words, words[1:])
              if p["status"] == "read" and int(p["last"]) + 1 == int(w["first"])}
    for start, word, mask, after, target in tests:
        if after is None and start in before:
            yield start, word, mask, before[start], target


def count(path, ids, right, left):
    counts = defaultdict(Counter)
    reverse = defaultdict(Counter)
    for number in ids:
        text = (path / f"{number}.txt").read_text(encoding="utf8")
        start, = re.finditer(r"^\*\*\* START OF .*\n", text, re.M)
        end, = re.finditer(r"^\*\*\* END OF ", text, re.M)
        body = text[start.end():end.start()]
        prev, last = None, 0
        for match in re.finditer(r"[^\W\d_]+", body):
            word = normalize(match.group())
            if word:
                counts[None][word] += 1
                if prev and body[last:match.start()].isspace():
                    if word in right:
                        counts[word][prev] += 1
                    if prev in left:
                        reverse[prev][word] += 1
            prev, last = word, match.end()
    reverse[None] = counts[None]
    return counts, reverse


if __name__ == "__main__":
    tests = list(trials())
    left = list(left_trials(tests))
    groups = {"Las Casas": [49298, 50351, 53171, 56283, 53131],
              "Cieza and Acosta": [25255, 70219, 50430]}
    data = [count(Path(sys.argv[1]), ids, {t[3] for t in tests}, {t[3] for t in left})
            for ids in groups.values()]
    for label, cases, sources in zip(("single and right", "left"), (tests, left), zip(*data)):
        print(label)
        pooled = defaultdict(Counter)
        for name, counts in zip(groups, sources):
            report(name, counts, cases)
            for key, values in counts.items():
                pooled[key].update(values)
        report("pooled", pooled, cases)
        report("shared unique only", pooled, cases, sources)
