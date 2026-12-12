"""Search the last two words before the price, withholding the entire voyage passage."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

from capacity_check import pattern_at, sign_evidence
from freight_pairs import lexicon, records
from freight_protocols import pages
from replay import rows


def endings(mask, forms):
    by_length = defaultdict(list)
    for word in forms:
        by_length[len(word)].append(word)

    @lru_cache(None)
    def options(start, stop):
        result = []
        pattern = mask[start-186:stop-186]
        for word in by_length[len(pattern)]:
            errors = tuple(i for i, (c, t) in enumerate(zip(pattern, word), start)
                           if c != "?" and c != t)
            if len(errors) <= 2:
                result.append((word, errors))
        return result

    for start in range(186, 204):
        for split in range(start+1, 205):
            for a, x in options(start, split):
                for b, y in options(split, 205):
                    if len(x) + len(y) <= 2:
                        yield start, split, a, b, x + y


def main(first, second, academy):
    sources = {"I": pages(first, 64, 515, True), "II": pages(second, 6, 398, True),
               "Academy": records(academy)}
    signs = " ".join(row["reviewed_groups"] for row in rows("decipherment.tsv")).split()
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                 and (int(w["last"]) < 137 or int(w["first"]) > 277)]
        mask, counts = pattern_at(signs, sign_evidence(signs, train), 186, 204)
        print(face, mask, counts)
        for name, docs in sources.items():
            trials = list(endings(mask, lexicon(docs)))
            print(name, "forms at each start, at most one substitution")
            for i in range(186, 204):
                hits = [(a, b, x) for start, _, a, b, x in trials if start == i and len(x) <= 1]
                if hits:
                    print(i, len(hits), sorted({a for a, _, _ in hits}))
            print("covering 193 in the first word")
            for cost in range(3):
                hits = [(a, b, x) for start, split, a, b, x in trials
                        if start <= 193 < split and len(x) == cost]
                print(cost, len(hits), sorted({a for a, _, _ in hits}))
                if cost == 1:
                    print(sorted(hits))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
