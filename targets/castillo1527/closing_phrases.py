"""Compare the independent reader's last four lines with four Castillo texts."""
from collections import defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from naming_scan import verso
from office_scan import training
from replay import rows


# First words of the bodies in the Poppler text layers.
OPENINGS = {46: "Desde la ysla", 47: "Esta es para", 54: "Asy por", 68: "en Honduras y Higueras"}


def phrases(paths):
    found = defaultdict(set)
    for n, path in zip((46, 47, 54, 68), paths, strict=True):
        for page, text in enumerate(path.read_text().split("\f"), 1):
            if page == 1:
                text = text[text.index(OPENINGS[n]):]
            for m in re.finditer(r"(?<!\w)(?=([^\W\d_]+(?:\s+[^\W\d_]+)+)\b)", text):
                words = m[1].split()
                for size in range(2, len(words)+1):
                    raw = " ".join(words[:size])
                    seq = normalize(raw.replace(" ", ""))
                    if len(seq) > 66:
                        break
                    found[seq].add((n, page, raw))
    return found


def matches(mask, source, offset):
    for text in sorted(source, key=lambda x: (-len(x), x)):
        for i in range(len(mask)-len(text)+1):
            wrong = []
            for j, c in enumerate(text, i):
                if mask[j] not in ("?", c):
                    wrong.append(j + offset)
                    if len(wrong) > 1:
                        break
            if len(wrong) <= 1:
                yield i + offset, i + offset + len(text) - 1, text, tuple(wrong)


def report(mask, source, offset):
    best = {}
    for start, end, text, errors in matches(mask, source, offset):
        level = len(errors)
        if level not in best:
            best[level] = len(text)
        if best[level] == len(text):
            print(start, end, errors, sorted(source[text]))
        if len(best) == 2 and len(text) < min(best.values()):
            break


def main(paths):
    signs = verso()
    train = training()
    source = phrases(paths)
    print("training words", len(train), "distinct strings", len(source))
    for last in (540, 573):
        if last == 573:
            train = [w for w in rows("word_alignment.tsv") if w["status"] == "read"
                     and int(w["first"]) >= 366 and int(w["last"]) <= last]
        evidence = sign_evidence(signs, train)
        mask = pattern_at(signs, evidence, last + 1, 606)[0]
        print("training through", last, mask)
        report(mask, source, last + 1)
        for i in (575, 577, 582, 583):
            print(i, signs[i-1], dict(evidence[signs[i-1]]))
        if last == 540:
            for omit in ((54,), (68,), (54, 68)):
                kept = {s: {r for r in places if r[0] not in omit}
                        for s, places in source.items()}
                print("excluding", omit)
                report(mask, {s: v for s, v in kept.items() if v}, last + 1)

    reviewed = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    recto = [w for w in rows("word_alignment.tsv") if int(w["last"]) <= 365]
    mask = pattern_at(reviewed, sign_evidence(reviewed, recto), 541, 606)[0]
    print("reviewed signs, training on recto", mask)
    report(mask, source, 541)


if __name__ == "__main__":
    main(list(map(Path, sys.argv[1:])))
