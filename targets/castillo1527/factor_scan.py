"""Locate el ... e yo on the recto using only verso word readings."""
from collections import Counter
from hashlib import sha256
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import re
import sys

from capacity_check import normalize, sign_evidence, pattern_at
from office_scan import vocabulary
from replay import rows


def lexicon(path):
    assert sha256(path.read_bytes()).hexdigest() == "6975dddec3d5d2c676069537bc67b4b5f786c65c5d4cf6703a82acf779ac9ec1"
    entries = (line.split("/")[0] for line in path.read_text().splitlines())
    return {normalize(e) for e in entries if e.isalpha()}


def frames(mask):
    for n in range(3, 13):
        for i in range(len(mask) - n - 4):
            window = mask[i:i+n+5]
            if all(a in (b, "?") for a, b in zip(window[:2]+window[-3:], "eleio")):
                yield i+1, window[2:-3]


def main(dictionary, regional):
    vocab = lexicon(dictionary)
    training = [w for w in rows("word_alignment.tsv")
                if int(w["first"]) >= 366 and w["status"] == "read"]

    @lru_cache(None)
    def choices(pattern):
        fits = re.compile(pattern.replace("?", ".")).fullmatch
        return sorted(w for w in vocab if len(w) == len(pattern) and fits(w))

    def hits(mask):
        for i, pattern in frames(mask):
            window = mask[i-1:i+len(pattern)+4]
            if choices(pattern):
                yield window.count("?"), i, pattern, len(choices(pattern))

    print("training words", len(training))
    for field in ("cipher_groups", "reviewed_groups"):
        signs = [s.lstrip("?") for row in rows("decipherment.tsv") for s in row[field].split()]

        @lru_cache(None)
        def rank(pattern):
            result = sorted(hits(pattern))
            best = [(i, m) for cost, i, m, _ in result if cost == result[0][0]]
            target = (166, pattern[167:173])
            if best != [target]:
                return "tie" if target in best else "behind"
            return "unique" if choices(target[1]) == ["factor"] else "ambiguous word"

        def mask(drop=()):
            evidence = sign_evidence(signs, [w for w in training if w["first"] not in drop])
            return pattern_at(signs, evidence, 1, 365)[0]

        baseline = mask()
        print(field, baseline[165:176], len(list(frames(baseline))), sorted(hits(baseline)))
        if field == "cipher_groups":
            continue
        for entries in (vocabulary(None), vocabulary(regional), sorted(vocab)):
            print(len(entries), sorted(w for w in entries if re.fullmatch(".actor", w)))
        for size in (1, 2, 3):
            tests = Counter()
            for drop in combinations([w["first"] for w in training], size):
                pattern = mask(drop)
                verdict = rank(pattern)
                if verdict != "unique" and not tests[verdict]:
                    print(verdict, drop, pattern[165:176], choices(pattern[167:173]))
                    print(sorted(hits(pattern))[:3])
                tests[verdict] += 1
            print(size, sum(tests.values()), tests)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
