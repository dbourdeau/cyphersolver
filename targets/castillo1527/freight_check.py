"""Compare the two word divisions at the end of Castillo's freight phrase."""
import argparse
import sys
from pathlib import Path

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, help="use this UTF-8 Spanish corpus for the five-letter model")
    args = parser.parse_args()

    signs = [label for row in rows("decipherment.tsv") for label in row["reviewed_groups"].split()]
    start, end, site = 142, 158, 151
    words = rows("word_alignment.tsv")
    training = [word for word in words
                if int(word["last"]) < start or int(word["first"]) > end]
    pattern, counts = pattern_at(signs, sign_evidence(signs, training), start, end)
    offset = site - start
    print(f"{start}–{end} from accepted words outside the passage: {pattern}")
    print("Other positions supporting each sign:", counts)
    print(f"Position {site} has label {signs[site - 1]}, occurring {signs.count(signs[site - 1])} time(s).")

    if args.corpus:
        text = lm.norm(args.corpus.read_text(encoding="utf-8"), "early", False)
        if len(text) < 5:
            parser.error("--corpus needs at least five letters after normalization")
        models = {n: lm.DenseLM.build(text, n, lm.alphabet("early", False)) for n in range(1, 6)}
    else:
        models = {n: lm.load("es-golden-age-nospace", order=n) for n in range(1, 6)}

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
