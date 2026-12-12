"""Test the independent reader's plume without supplying que, word breaks or a key."""
import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

from capacity_check import normalize, sign_evidence
from capacity_quantities import cardinals, letters
from naming_scan import verso
from replay import rows


def mask(signs, training):
    ev = sign_evidence(signs, training)
    return "".join(next(iter(ev[g])) if len(ev[g]) == 1 else "?" for g in signs)


def fillings(text, pattern, i):
    # Count overlapping matches including those spanning a word boundary.
    rx = re.compile("(?=(" + pattern.replace("?", ".") + "))")
    return Counter(m[1][i] for m in rx.finditer(text))


def capacities(pattern):
    hits = set()
    for number, spellings in cardinals().items():
        for spelling in spellings:
            word = letters(spelling)
            if len(word) not in (6, 7):
                continue
            for gap in (range(7) if len(word) == 6 else [None]):
                part = pattern if gap is None else pattern[:gap] + pattern[gap+1:]
                if re.fullmatch(part.replace("?", "."), word):
                    hits.add((number, word, None if gap is None else 186 + gap))
    return sorted(hits)


def transfer(signs, baseline, initial):
    for column in ("cipher_groups", "reviewed_groups"):
        labels = [g.lstrip("?") for r in rows("decipherment.tsv") for g in r[column].split()]
        assert len(labels) == len(signs)
        values = []
        for label in labels[185:192]:
            indexes = [i for i in range(365, len(signs)) if labels[i] == label]
            reader = {signs[i] for i in indexes}
            value = baseline[indexes[0]] if len(reader) == 1 else "?"
            if reader == {"plume"}:
                value = initial
            values.append(value)
            print(column, label, sorted(reader), value)
        pattern = "".join(values)
        for trial in (pattern, "?" + pattern[1:]):
            print(trial, capacities(trial))


def main(paths):
    signs = verso()
    training = [w for w in rows("word_alignment.tsv") if w["status"] == "read"
                and int(w["first"]) >= 366 and normalize(w["reading"]) != "que"
                and (int(w["last"]) < 417 or int(w["first"]) > 539)]
    baseline = mask(signs, training)
    print(len(training), "words", signs[435:442], baseline[435:442])
    variants = {}
    for omit in training:
        pattern = mask(signs, [w for w in training if w != omit])[435:442]
        if pattern != baseline[435:442]:
            variants[omit["first"]] = pattern
    choices = set()
    for path in paths:
        data = path.read_bytes()
        text = re.sub("[^a-z]", "", normalize(data.decode()))
        print(path.name, sha256(data).hexdigest(), len(text))
        choices.update(fillings(text, baseline[435:442], 2))
        for j in range(416, 539 - 6):
            pattern = baseline[j:j+7]
            if pattern.count("?") == 1 and "?" in pattern[1:-1]:
                print(j+1, pattern, fillings(text, pattern, pattern.index("?")).most_common())
        for pos, pattern in variants.items():
            print("omit", pos, pattern, fillings(text, pattern, 2).most_common())

    transfer(signs, baseline, next(iter(choices)) if len(choices) == 1 else "?")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+")
    main(parser.parse_args().files)
