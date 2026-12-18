"""Offline route refit on entire cases, including both treatments of the 3138 overflow."""
import gzip
import json
import re

import numpy as np

from replay import HERE, ROUTE, cases, route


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


def permutations(n, grid):
    for width in range(2, 41):
        down = np.array(route(n, width, n))
        inverse = np.argsort(down)
        yield down
        yield inverse
        yield inverse[inverse]
        if grid < n:
            yield np.array(route(n, width, grid))


def check(doc, spec, body, lookup):
    # Row zero is the real case. Keep unknown positions fixed in every control.
    rng = np.random.default_rng(int(doc))
    n, grid = len(body), spec["grid_slots"]
    samples = np.tile([26 if c == "?" else ord(c) - 65 for c in body], (10001, 1)).astype(np.int32)
    known = samples[0] != 26
    samples[1:, known] = rng.permuted(samples[1:, known], axis=1)
    best = np.zeros(len(samples), dtype=np.int32)
    selected = tuple(route(n, ROUTE["columns"], grid))
    family = set(map(tuple, permutations(n, grid)))
    for idx in family:
        x = samples[:, idx]
        grams = ((x[:, :-3] * 27 + x[:, 1:-2]) * 27 + x[:, 2:-1]) * 27 + x[:, 3:]
        scores = lookup[grams].sum(axis=1)
        best = np.maximum(best, scores)
        if idx == selected:
            observed = scores[0]
    print(doc, len(family), observed, best[0], best[1:].max(), len(best) - 1,
          np.count_nonzero(best[1:] >= observed), sep="\t")


if __name__ == "__main__":
    table = weights()
    print("case\troutes\tselected\tbest_real\tmax_shuffled\tshuffles\tge_selected")
    for case, spec, body, _ in cases():
        check(case, spec, body, table)
