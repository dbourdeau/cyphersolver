"""Check the text before the overwritten sign and the two following surnames."""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from closing_phrases import OPENINGS
from naming_scan import verso
from replay import rows


def windows(paths, correction):
    # Up to eight retained letters plus at most three skipped words.
    for doc, path in zip((46, 47, 54, 68), paths, strict=True):
        for page, body in enumerate(path.read_text().split("\f"), 1):
            if page == 1:
                body = body[body.index(OPENINGS[doc]):]
            if correction and (doc, page) == (46, 2):
                assert body.count("que nunca podro") == 1
                body = body.replace("que nunca podro", "que nunca podra")
            tokens = list(re.finditer(r"\b[^\W\d_]+\b", body))
            for i in range(len(tokens)):
                words = []
                for j in range(i, min(i + 11, len(tokens))):
                    if j > i and not body[tokens[j-1].end():tokens[j].start()].isspace():
                        break
                    words.append(tokens[j][0])
                    yield doc, page, tuple(words)


def collect(paths, correction):
    short, full = defaultdict(set), defaultdict(set)
    for doc, page, words in windows(paths, correction):
        seq = tuple(map(normalize, words))
        ref = (doc, page, " ".join(words))
        for size in range(4):
            for start in (range(1, len(seq)-size) if size else (0,)):
                text = "".join(seq[:start] + seq[start+size:])
                if len(text) == 8:
                    short[text].add((ref, start, size))
        if len(words) == 4:
            for order in permutations(range(4)):
                a, b, _, d = (seq[i] for i in order)
                if len(a+b) == 8 and len(d) == 9:
                    full[a+b, d].add((ref, order))
    return short, full


def masks():
    for field, face in (("reviewed_groups", "179r"), ("reviewed_groups", "179v"),
                        ("cipher_groups", "179r"), ("reader", "179v")):
        signs = verso() if field == "reader" else " ".join(
            r[field] for r in rows("decipherment.tsv")).replace("?", "").split()
        train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                 and (int(w["last"]) < 417 or int(w["first"]) > 498)
                 and int(w["last"]) < 592]
        key = sign_evidence(signs, train)
        yield field, face, [pattern_at(signs, key, i, j)[0]
                            for i, j in ((457, 464), (467, 475), (593, 601))]


def errors(mask, text):
    return tuple(i for i, (c, d) in enumerate(zip(mask, text, strict=True))
                 if c != "?" and c != d)


def main(paths):
    for correction in (False, True):
        short, full = collect(paths, correction)
        print("page correction", correction, "distinct", len(short), len(full))
        for field, face, parts in masks():
            print(field, face, parts)
            for text, refs in short.items():
                if not errors(parts[0], text):
                    print("short", text, sorted(refs))
            for n in (1, 2):
                scores = defaultdict(list)
                positions = [*range(457, 465), *range(467, 476), *range(593, 602)]
                for (left, right), refs in full.items():
                    diff = errors("".join(parts[:1+n]), left + right*n)
                    scores[len(diff)].append((left, right, [positions[i] for i in diff],
                                              sorted(refs)))
                best, second = sorted(scores)[:2]
                print(n, "surname(s)", best, "next", second, sorted(scores[best]))


if __name__ == "__main__":
    main(list(map(Path, sys.argv[1:])))
