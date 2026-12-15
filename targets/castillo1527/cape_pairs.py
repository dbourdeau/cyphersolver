"""Find repeated recto passages using only accepted verso readings."""
from collections import Counter, defaultdict
from itertools import combinations

from capacity_check import pattern_at, sign_evidence
from replay import rows


def mask(column, omit=()):
    signs = " ".join(r[column] for r in rows("decipherment.tsv")).split()
    training = [w for w in rows("word_alignment.tsv")
                if int(w["first"]) >= 366 and w["status"] == "read"
                and int(w["first"]) not in omit]
    return pattern_at(signs, sign_evidence(signs, training), 1, 365)[0]


def scores(text, width=None):
    # For each shift, retain the best run of agreeing assigned letters.
    # A conflict breaks a run. Neither copy may overlap the other.
    result = defaultdict(set)
    for shift in range(1, len(text)):
        hits = []
        for i, (a, b) in enumerate(zip(text, text[shift:])):
            if "?" in (a, b):
                continue
            if a != b:
                hits.clear()
                continue
            hits.append(i)
            while hits[-1] - hits[0] >= min(width or shift, shift):
                hits.pop(0)
            result[len(hits)].add((shift, hits[0]+1, hits[-1]+1))
    return result


if __name__ == "__main__":
    for column in ("cipher_groups", "reviewed_groups"):
        text = mask(column)
        print(column, text[45:59], text[314:328])
        for width in (10, 12, 14, 16, 18, None):
            table = scores(text, width)
            best = max(table)
            print(width, best, sorted(table[best]))
        starts = [int(w["first"]) for w in rows("word_alignment.tsv")
                  if int(w["first"]) >= 366 and w["status"] == "read"]
        for size in (1, 2):
            outcomes = Counter()
            for omitted in combinations(starts, size):
                table = scores(mask(column, omitted))
                shifts = {d for d, _, _ in table[max(table)]}
                outcomes["unique" if shifts == {269} else
                         "tie" if 269 in shifts else "behind"] += 1
            print(size, outcomes)
