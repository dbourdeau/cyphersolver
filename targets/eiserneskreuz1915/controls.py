"""Whole-body shuffle check. German weights follow the 15-column study (PR #2473)."""
import gzip
import json
import re

import numpy as np

from replay import HERE, KEY, cases, route


def weights():
    """Frequency of each four-letter sequence within words of the repository's German lexicon."""
    with gzip.open(HERE.parents[1] / "lang/lexicons/de.json.gz", "rt", encoding="utf-8") as f:
        lexicon = json.load(f)
    counts = np.zeros(27**4, dtype=np.int64)
    for word, freq in lexicon.items():
        word = word.upper().replace("Ä", "AE").replace("Ö", "OE").replace("Ü", "UE")
        if not re.fullmatch("[A-Z]+", word):
            continue
        code = 0
        for j, ch in enumerate(word):
            code = (code * 27 + ord(ch) - 65) % 27**4
            if j >= 3:
                counts[code] += freq
    return np.rint(100 * np.log1p(counts)).astype(np.int32)


def check(doc, spec, body, lookup):
    # First row is the original. Use the same shuffles for every rule.
    rng = np.random.default_rng(int(doc))
    rows = np.tile([ord(ch) - 65 for ch in body], (100001, 1)).astype(np.int32)
    rows[1:] = rng.permuted(rows[1:], axis=1)
    best = np.zeros(len(rows), dtype=np.int64)
    for order, ranks in KEY["ranks"].items():
        for passes, nulls in ((1, 0), (2, 2)):
            idx, _ = route(len(body), ranks, passes, nulls)
            x = rows[:, idx]
            grams = ((x[:, :-3] * 27 + x[:, 1:-2]) * 27 + x[:, 2:-1]) * 27 + x[:, 3:]
            scores = lookup[grams].sum(axis=1)
            best = np.maximum(best, scores)
            if (order, passes, nulls) == (spec["order"], spec["passes"], spec["nulls"]):
                selected = scores
    print(doc, selected[0], best[0], len(rows) - 1, np.count_nonzero(selected[1:] >= selected[0]),
          np.count_nonzero(best[1:] >= selected[0]), sep="\t")


if __name__ == "__main__":
    table = weights()
    print("case\tselected\tbest_of_four\tshuffles\tfixed_ge_selected\tbest_of_four_ge_selected")
    for case, spec, body in cases():
        check(case, spec, body, table)
