"""Check all consecutive phrases of nine letters without assuming word breaks."""
from collections import defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from freight_pairs import records
from freight_protocols import pages
from replay import rows


def phrases(sources):
    index = defaultdict(set)
    for source, docs in sources.items():
        for page, text in docs.items():
            tokens = list(re.finditer(r"\b[^\W\d_]+\b", text))
            for i, token in enumerate(tokens):
                word = ""
                for j in range(i, min(len(tokens), i + 9)):
                    if j > i and not text[tokens[j-1].end():tokens[j].start()].isspace():
                        break
                    word += normalize(tokens[j][0])
                    if len(word) == 9:
                        phrase = " ".join(t[0] for t in tokens[i:j+1])
                        index[word].add((source, page, phrase))
                    if len(word) >= 9:
                        break
    return index


def main(first, second, academy, account):
    sources = {"I": pages(first, 64, 515, True), "II": pages(second, 6, 398, True),
               "Academy": records(academy), "1519": pages(account, 1, 390, True)}
    index = phrases(sources)
    print(len(index), "strings,", sum(any(len(p.split()) == 3 for _, _, p in refs)
                                        for refs in index.values()), "with a three-word witness")
    for phrase in ("unbarcode", "unbarcoen"):
        print(phrase, sorted(index.get(phrase, ())))
    for field in ("cipher_groups", "reviewed_groups"):
        signs = " ".join(r[field] for r in rows("decipherment.tsv")).replace("?", "").split()
        assert len(signs) == 606
        trials = [("179r", ()), ("179v", ()), ("", ())]
        if field == "reviewed_groups":
            trials.extend(("179r", skip) for skip in ((46,), (297, 321), (46, 297, 321)))
        for face, skip in trials:
            train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                     and int(w["first"]) not in skip
                     and (int(w["last"]) < 137 or int(w["first"]) > 277)]
            mask = pattern_at(signs, sign_evidence(signs, train), 177, 185)[0]
            print(field, face or "both", "omit", skip, mask)
            hits = defaultdict(list)
            for word in index:
                errors = tuple(i for i, (x, y) in enumerate(zip(mask, word, strict=True), 177)
                               if x != "?" and x != y)
                if len(errors) <= 1:
                    hits[errors].append(word)
            for errors, words in sorted(hits.items()):
                print(errors, sorted(words))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
