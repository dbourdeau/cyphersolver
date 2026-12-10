"""Compare possible readings of similar signs with five-letter Spanish contexts."""
import argparse
import sys
from itertools import combinations
from pathlib import Path

from capacity_check import pattern_at, sign_evidence
from replay import rows

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm


def free_pair_check(by_site, alphabet):
    # Each occurrence may choose either letter. No membership or group size is fixed.
    ranked = []
    for first, second in combinations(alphabet, 2):
        site_scores = {i: max(scores[first], scores[second]) for i, scores in by_site.items()}
        ranked.append((sum(site_scores.values()), first, second, site_scores))
    ranked.sort(key=lambda row: row[0], reverse=True)
    print(f"{len(ranked)} letter pairs tested, {sum(row[0] == ranked[0][0] for row in ranked)} tied for first")
    for total, first, second, _ in ranked[:3]:
        print(f"Allowed {first}/{second}: {total:.3f}")
    _, first, second, _ = ranked[0]
    for i, scores in by_site.items():
        assigned = first if scores[first] > scores[second] else second
        if scores[first] == scores[second]:
            assigned = f"{first}/{second}"
        remaining = [(sum(score for j, score in site_scores.items() if i != j), a, b)
                     for _, a, b, site_scores in ranked]
        best_score = max(score for score, _, _ in remaining)
        pairs = [f"{a}/{b}" for score, a, b in remaining if score == best_score]
        without_site = pairs[0] if len(pairs) == 1 else f"{len(pairs)} tied"
        leading = sorted(scores, key=scores.get, reverse=True)[:3]
        local = ", ".join(f"{a} {scores[a]:.3f}" for a in leading)
        print(f"Site {i + 1}: {assigned}, local leaders {local}, pair without site {without_site}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--eights", action="store_true", help="compare the twenty 8-shaped signs")
    mode.add_argument("--two-values", metavar="LABEL", help="try every letter pair for this sign")
    parser.add_argument("--corpus", type=Path, help="train the spelling model on this UTF-8 text")
    args = parser.parse_args()
    signs = [s for row in rows("decipherment.tsv") for s in row["reviewed_groups"].split()]
    # Pool the two forms again. Enumerating partitions does not use the graphic distinction.
    labels = {"8", "closedEight"} if args.eights else {"loopSlash", "uprightTwoEyes"}
    if args.two_values:
        labels = {args.two_values}
    sites = [i for i, s in enumerate(signs) if s in labels]
    if not sites:
        parser.error("no occurrences of the requested label")
    if not args.two_values:
        assert len(sites) == (20 if args.eights else 6)
    training = [w for w in rows("word_alignment.tsv")
                if not any(int(w["first"]) <= i + 1 <= int(w["last"]) for i in sites)]
    evidence = sign_evidence(signs, training)
    text, _ = pattern_at(signs, evidence, 1, len(signs))
    if args.corpus:
        corpus = lm.norm(args.corpus.read_text(encoding="utf-8"), "early", False)
        if len(corpus) < 5:
            parser.error("--corpus needs at least five letters after normalization")
        model = lm.DenseLM.build(corpus, 5, lm.alphabet("early", False))
    else:
        model = lm.load("es-golden-age-nospace", order=5)
    by_site = {}
    for i in sites:
        windows = []
        for start in range(max(0, i - 4), min(i, len(signs) - 5) + 1):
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
    if args.two_values:
        free_pair_check(by_site, model.alpha)
        return
    results = []
    for pair in combinations(sites, 2):
        pair_score, first = best(pair)
        rest_score, second = best([i for i in sites if i not in pair])
        results.append((pair_score + rest_score, pair, first, second))
    for score, pair, first, second in sorted(results, reverse=True):
        print(f"{pair[0] + 1},{pair[1] + 1}: {first}/{second} {score:.3f}")


if __name__ == "__main__":
    main()
