"""Compare the two word divisions at the end of Castillo's freight phrase."""
import argparse
import sys
from pathlib import Path

from capacity_check import pattern_at, sign_evidence
from replay import rows

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, help="use this UTF-8 Spanish corpus for the five-letter model")
    args = parser.parse_args()

    signs = [label for row in rows("decipherment.tsv") for label in row["reviewed_groups"].split()]
    start, end, site = 142, 158, 151
    training = [word for word in rows("word_alignment.tsv")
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
        model = lm.DenseLM.build(text, 5, lm.alphabet("early", False))
    else:
        model = lm.load("es-golden-age-nospace", order=5)

    # A final S can end the freight noun, leaving four-letter ASTA.
    # H and F can instead start five-letter HASTA and FASTA.
    for assumption, left in [("outside evidence", pattern[:offset]), ("fleyte", "fleyte"),
                             ("fleite", "fleite"), ("flete, blot cancelled", "flete")]:
        context = left[-4:] + "_" + pattern[offset + 1:offset + 5]
        windows = [context[i:i + 5] for i in range(len(context) - 4)
                   if "?" not in context[i:i + 5] and "_" in context[i:i + 5]]
        scores = {letter: sum(model.score(window.replace("_", letter)) for window in windows)
                  for letter in model.alpha}
        ranked = sorted(scores, key=scores.get, reverse=True)
        print(f"{assumption}: {', '.join(windows)}; best {ranked[0]}")
        print("  " + ", ".join(f"{letter} {scores[letter]:.3f} (rank {ranked.index(letter)+1})"
                               for letter in "hfs"))


if __name__ == "__main__":
    main()
