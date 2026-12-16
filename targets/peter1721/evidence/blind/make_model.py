#!/usr/bin/env python3
"""Build a general Russian quadrigram table without document-specific training."""

from array import array
from collections import Counter
from math import log
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ALPHABET = "абвгдежзийклмнопрстуфхцчшщъыьэюяі"
LETTERS = {letter: i for i, letter in enumerate(ALPHABET)}
HARD_ENDINGS = "бвгджзклмнпрстфхцчшщ"
OLD_IOTA = re.compile("и(?=[аеёиоуыэюя])")
WORD = re.compile("[а-яё]+")
SIZE = len(ALPHABET)


def count_quads(sentences):
    quads = Counter()
    trigrams = Counter()
    for sentence_index, sentence in enumerate(sentences):
        words = WORD.findall(sentence.lower().replace("ё", "е"))
        if sentence_index % 5 != 0:
            words = [OLD_IOTA.sub("і", w) + ("ъ" if w[-1] in HARD_ENDINGS else "")
                     for w in words]
        codes = [LETTERS[c] for word in words for c in word]
        for a, b, c, d in zip(codes, codes[1:], codes[2:], codes[3:]):
            prefix = (a * SIZE + b) * SIZE + c
            trigrams[prefix] += 1
            quads[prefix * SIZE + d] += 1
    return quads, trigrams


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: make_model.py SYNTAGRUS_CONLLU")
    with Path(sys.argv[1]).open(encoding="utf-8") as source:
        sentences = [line[9:] for line in source if line.startswith("# text = ")]
    quads, trigrams = count_quads(sentences)
    # Mix a smoothed conditional model with the joint quad frequency.
    # The joint term discourages mappings that create rare contexts everywhere.
    total = sum(quads.values())
    scores = array("f")
    for index in range(SIZE ** 4):
        count = quads[index] + .12
        conditional = count / (trigrams[index // SIZE] + SIZE * .12)
        joint = count / (total + SIZE ** 4 * .12)
        scores.append(.52 * log(conditional) + .48 * log(joint))
    with (HERE / "model.bin").open("wb") as target:
        scores.tofile(target)
    (HERE / "model-alphabet.txt").write_text(ALPHABET + "\n", encoding="utf-8")
    print(len(sentences), total, len(quads), SIZE)


if __name__ == "__main__":
    main()
