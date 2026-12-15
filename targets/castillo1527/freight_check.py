"""Compare the two word divisions at the end of Castillo's freight phrase."""
import argparse
import sys
from pathlib import Path

import numpy as np

from capacity_check import pattern_at, sign_evidence
from replay import rows

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm


def rank_gap(context, models, min_order=1):
    # Score the candidate and each following character that can still depend
    # on it, starting with however many characters are known to its left.
    site = context.index("_")
    terms = [context[max(0, end - 4):end + 1]
             for end in range(site, min(len(context), site + 5))]
    terms = [term for term in terms if len(term) >= min_order]
    scores = {c: sum(models[len(term)].score(term.replace("_", c)) for term in terms)
              for c in models[5].alpha}
    return sorted(scores, key=scores.get, reverse=True), scores


def check_known_letters(words, models):
    # Match the boundary's one known letter on the left and four on the right.
    # Keep each distinct six-letter string once, within one face and read words.
    samples = set()
    for face in ("179r", "179v"):
        text = "".join((w["working_decode"] if w["status"] == "read" else "?")
                       for w in words if w["from"].startswith(face))
        samples.update(text[i:i + 6] for i in range(len(text) - 5) if "?" not in text[i:i + 6])
    for method, min_order in (("complete five-letter windows", 5), ("all available context", 1)):
        hits = 0
        for sample in samples:
            ranked, _ = rank_gap(sample[0] + "_" + sample[2:], models, min_order)
            hits += ranked[0] == sample[1]
        print(f"Known-letter check ({method}): {hits}/{len(samples)} ranked first.")


def context_probability(pattern, tables, alphabet):
    """Total probability of a short pattern, summing over all '?' positions."""
    size = len(alphabet)
    # Each path stores the index of its last (at most four) letters.
    contexts = np.array([0])
    weights = np.array([1.0])
    for i, letter in enumerate(pattern):
        table = tables[min(i + 1, 5)]
        if letter == "?":
            weights = (weights[:, None] * table[contexts]).ravel()
            contexts = (contexts[:, None] * size + np.arange(size)).ravel() % size**4
        else:
            index = alphabet.index(letter)
            weights *= table[contexts, index]
            contexts = (contexts * size + index) % size**4
    return weights.sum()


def check_blots(signs, words, models):
    alphabet = models[1].alpha
    tables = {n: np.exp(m.lp.reshape(-1, len(alphabet))) for n, m in models.items()}

    def probability(pattern):
        return context_probability(pattern, tables, alphabet)

    def ratio(left, right):
        # The common probability of the observed left context cancels.
        return probability(left + "?" + right) / probability(left + right)

    # Withhold the contexts of both marks together from the sign evidence.
    training = [w for w in words if all(int(w["last"]) < a or int(w["first"]) > b
                                        for a, b in ((105, 114), (142, 158)))]
    evidence = sign_evidence(signs, training)
    ship, _ = pattern_at(signs, evidence, 106, 114)
    freight, _ = pattern_at(signs, evidence, 141, 155)
    print("Held-out contexts at r.6.14 and r.9.2:", ship, freight)
    left, right = freight[:7], freight[8:]
    cases = [
        ("ship", ship[:4], ship[5:]),
        ("freight, two known letters on left", left[-2:], right),
        ("freight, longer left context", left, right),
        ("freight, assuming t", left[-2:], "t" + right[1:]),
        ("freight, assuming f and t", "f" + left[-2:], "t" + right[1:]),
    ]
    for label, left, right in cases:
        masses = {c: probability(left + c + right) for c in alphabet}
        total = sum(masses.values())
        ranked = sorted(masses, key=masses.get, reverse=True)
        skipped = probability(left + right)
        leaders = ", ".join(f"{c} {masses[c] / total:.1%}" for c in ranked[:2])
        print(f"{label} ({left} | {right}): one/zero letters {total / skipped:.4f},",
              f"top conditional shares {leaders}")
        if label != "ship":
            spelling_mass = masses["i"] + masses["y"]
            print(f"  i+y share {spelling_mass / total:.2%}, i+y/zero {spelling_mass / skipped:.6f}")

    # For each accepted string test a simulated blot between two letters,
    # then one in place of a letter. The two cases share the left context.
    for before, after in ((4, "...."), (2, "?.?....")):
        length = before + len(after) + 1
        samples = set()
        for face in ("179r", "179v"):
            text = "".join(w["working_decode"] if w["status"] == "read"
                           and w["to"].startswith(face) else "|" for w in words
                           if w["from"].startswith(face))
            samples.update(text[i:i + length] for i in range(len(text) - length + 1)
                           if "|" not in text[i:i + length])
        correct = [0, 0]
        for text in samples:
            for missing in (0, 1):
                start = before + missing
                right = "".join("?" if mark == "?" else text[start + i]
                                for i, mark in enumerate(after))
                value = ratio(text[:before], right)
                correct[missing] += (value > 1 if missing else value < 1)
        print(f"{before} letters on left, right mask {after}, {len(samples)} distinct strings:",
              f"{correct[0]} correct for zero letters, {correct[1]} correct for one.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, help="use this UTF-8 Spanish corpus for the five-letter model")
    parser.add_argument("--blots", action="store_true", help="compare zero and one letter at the two blots")
    args = parser.parse_args()

    signs = [label for row in rows("decipherment.tsv") for label in row["reviewed_groups"].split()]
    # Keep the inferred t of toneladas out of the test of its only other
    # occurrence, including the known-letter controls. Preserve word breaks.
    words = rows("word_alignment.tsv")
    for word in words:
        if word["first"] == "193":
            word["status"] = "probable"

    if args.corpus:
        text = lm.norm(args.corpus.read_text(encoding="utf-8"), "early", False)
        if len(text) < 5:
            parser.error("--corpus needs at least five letters after normalization")
        models = {n: lm.DenseLM.build(text, n, lm.alphabet("early", False)) for n in range(1, 6)}
    else:
        models = {n: lm.load("es-golden-age-nospace", order=n) for n in range(1, 6)}

    if args.blots:
        check_blots(signs, words, models)
        return

    start, end, site = 142, 158, 151
    training = [word for word in words
                if int(word["last"]) < start or int(word["first"]) > end]
    pattern, counts = pattern_at(signs, sign_evidence(signs, training), start, end)
    offset = site - start
    print(f"{start}–{end} from accepted words outside the passage: {pattern}")
    print("Other positions supporting each sign:", counts)
    print(f"Position {site} has label {signs[site - 1]}, occurring {signs.count(signs[site - 1])} time(s).")

    # A final S can end the freight noun, leaving four-letter ASTA.
    # H and F can instead start five-letter HASTA and FASTA.
    right = pattern[offset + 1:offset + 5].split("?", 1)[0]
    for assumption, left in [("outside evidence", pattern[:offset]), ("fleyte", "fleyte"),
                             ("fleite", "fleite"), ("flete, blot cancelled", "flete")]:
        left = left.rsplit("?", 1)[-1]
        context = left[-4:] + "_" + right
        ranked, scores = rank_gap(context, models)
        print(f"{assumption}: {context}; best {ranked[0]}")
        print("  " + ", ".join(f"{letter} {scores[letter]:.3f} (rank {ranked.index(letter)+1})"
                               for letter in "hfs"))

    check_known_letters(words, models)


if __name__ == "__main__":
    main()
