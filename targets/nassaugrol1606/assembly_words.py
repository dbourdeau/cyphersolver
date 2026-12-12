"""Test B08 word matches with and without point counts."""

import sys
from collections import Counter

from opening_check import DIRECTORY, differences, read_tsv, words

sys.path.insert(0, str(DIRECTORY.parent.parent))
from lang import corpora, lm


def main():
    text = lm.norm(corpora.text(lm.registry()[0]["de-1500s"]["sources"]), "early")
    period = Counter(text.replace("u", "v").split())
    lex = {w.replace("u", "v").replace("j", "i") for w in words}
    samples = read_tsv("frame04-samples.tsv")
    for n in (56, 55, 34, 35):
        signs = samples[n - 1]["signs"].split()
        pool = sorted(w for w in period.keys() | lex if len(w) == len(signs))
        print(n, len(pool))
        for dots in (True, False):
            matches = [(w, period[w], w in lex) for w in pool
                       if not differences(w, signs, dots)]
            print("dots", dots, matches)


if __name__ == "__main__":
    main()
