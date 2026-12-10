"""Rank the 15 ways to separate two of six looped signs, using surrounding letters only."""
import sys
from itertools import combinations
from pathlib import Path

from capacity_check import pattern_at, sign_evidence
from replay import rows

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm


def main():
    signs = [s for row in rows("decipherment.tsv") for s in row["reviewed_groups"].split()]
    # Pool the two forms again. Enumerating partitions does not use the graphic distinction.
    sites = [i for i, s in enumerate(signs) if s in {"loopSlash", "uprightTwoEyes"}]
    assert len(sites) == 6
    training = [w for w in rows("word_alignment.tsv")
                if not any(int(w["first"]) <= i + 1 <= int(w["last"]) for i in sites)]
    evidence = sign_evidence(signs, training)
    text, _ = pattern_at(signs, evidence, 1, len(signs))
    model = lm.load("es-golden-age-nospace", order=5)
    by_site = {}
    for i in sites:
        windows = []
        for start in range(i - 4, i + 1):
            window = text[start:i] + "_" + text[i + 1:start + 5]
            if "?" not in window:
                windows.append(window)
        print(i + 1, *windows)
        by_site[i] = {a: sum(model.score(w.replace("_", a)) for w in windows)
                      for a in model.alpha}

    def best(group):
        return max((sum(by_site[i][a] for i in group), a) for a in model.alpha)

    score, letter = best(sites)
    print(f"Single group: {letter} {score:.3f}")
    results = []
    for pair in combinations(sites, 2):
        pair_score, first = best(pair)
        rest_score, second = best([i for i in sites if i not in pair])
        results.append((pair_score + rest_score, pair, first, second))
    for score, pair, first, second in sorted(results, reverse=True):
        print(f"{pair[0] + 1},{pair[1] + 1}: {first}/{second} {score:.3f}")


if __name__ == "__main__":
    main()
