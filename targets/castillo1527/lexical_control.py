"""Run lexical_protocol.md on local copies of the six pinned files."""
from collections import Counter, defaultdict
from pathlib import Path
import sys
import unicodedata

from replay import rows


def normalize(form):
    text = unicodedata.normalize("NFD", form.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = text.replace("v", "u").replace("y", "i")
    return text if text.isascii() and text.isalpha() else None


def trials():
    targets = {62: "?inco", 74: "?on", 193: "?oneladas", 460: "po?lo"}
    words = rows("word_alignment.tsv")
    for i, row in enumerate(words):
        start = int(row["first"])
        word = normalize(row["reading"])
        if start in targets:
            masks = [targets[start]]
        elif row["status"] == "read" and len(word) >= 3:
            masks = [word[:j] + "?" + word[j+1:] for j in range(len(word))]
        else:
            continue
        for mask in masks:
            assert mask.replace("?", word[mask.index("?")]) == word
            yield start, word, mask, None, start in targets
            if i+1 < len(words) and words[i+1]["status"] == "read":
                assert int(row["last"]) + 1 == int(words[i+1]["first"])
                yield start, word, mask, normalize(words[i+1]["reading"]), start in targets


def count(path, name, queries):
    counts = defaultdict(Counter)
    for split in ("train", "dev", "test"):
        with (path / f"es_{name}-ud-{split}.conllu").open(encoding="utf8") as f:
            prev = None
            for line in f:
                if not line.strip():
                    prev = None
                    continue
                fields = line.split("\t", 2)
                if not fields[0].isdigit():
                    continue
                word = normalize(fields[1])
                if word:
                    counts[None][word] += 1
                    if prev and word in queries:
                        counts[word][prev] += 1
                prev = word
    return counts


def report(name, counts, tests, sources=()):
    stats = defaultdict(Counter)
    misses = defaultdict(list)
    print(name, sum(counts[None].values()), "tokens")
    for start, word, mask, after, target in tests:
        vocab = counts[after]
        hits = {w: vocab[w] for c in "abcdefghijklmnopqrstuvwxyz"
                if (w := mask.replace("?", c)) in vocab}
        if sources and (len(hits) != 1 or
                        not all(next(iter(hits)) in source[after] for source in sources)):
            continue
        if target:
            print(start, mask, after or "-", hits)
            continue
        mode = "pair" if after else "single"
        if not hits:
            outcome = "zero"
        elif len(hits) > 1:
            outcome = "multiple"
        elif word in hits:
            outcome = "correct"
        else:
            outcome = "wrong"
            misses[mode].append((start, mask, word, after, next(iter(hits))))
        stats[mode, "all"][outcome] += 1
        if mask.startswith("?"):
            stats[mode, "initial"][outcome] += 1
    for key, tally in sorted(stats.items()):
        print(*key, sum(tally.values()), dict(tally))
    for mode, errors in misses.items():
        print(mode, errors)


if __name__ == "__main__":
    tests = list(trials())
    queries = {t[3] for t in tests if t[3]}
    pooled = defaultdict(Counter)
    sources = []
    for name in ("ancora", "gsd"):
        counts = count(Path(sys.argv[1]), name, queries)
        sources.append(counts)
        report(name, counts, tests)
        for after, values in counts.items():
            pooled[after].update(values)
    report("pooled", pooled, tests)
    report("shared unique only", pooled, tests, sources)
