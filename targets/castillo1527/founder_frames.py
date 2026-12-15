"""Compare two unsupplied nine-letter names with their flanks in regional prose."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from founder_words import errors
from naming_scan import verso
from replay import rows


def masks():
    for field, face in (("reviewed_groups", "179r"), ("reviewed_groups", "179v"),
                        ("cipher_groups", "179r"), ("reader", "179v")):
        signs = verso() if field == "reader" else " ".join(
            r[field] for r in rows("decipherment.tsv")).replace("?", "").split()
        train = [w for w in rows("word_alignment.tsv")
                 if w["from"].startswith(face) and w["to"].startswith(face)
                 and (int(w["last"]) < 417 or 498 < int(w["first"]) <= int(w["last"]) < 582)]
        key = sign_evidence(signs, train)
        yield field, face, [pattern_at(signs, key, i, j)[0]
                            for i, j in ((460, 464), (467, 475), (584, 591), (593, 601))]


def collect(paths, omit_heading):
    names = Counter()
    frames = {5: [], 8: []}
    for path in paths:
        for page, raw in enumerate(path.read_text().split("\f"), 1):
            if omit_heading and path.name == "01.txt" and page == 232:
                start = raw.index("XLVII")
                end = raw.index("/f.° 133/", start)
                raw = raw[:start] + raw[end:]
            words = re.findall("[a-z]+", re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", normalize(raw)))
            for i, w in enumerate(words):
                if len(w) != 9:
                    continue
                names[w] += 1
                # Require whole words on each side of the single unscored token.
                size = 0
                for j in range(i-2, -1, -1):
                    size += len(words[j])
                    if size > 8:
                        break
                    if size in frames:
                        frames[size].append(("".join(words[j:i-1]), words[i-1], w, path.name, page))
    return names, frames


def paired(frames, masks, exact_left=False):
    # Allow variant surnames, but require the same unscored intervening word.
    best = []
    for size, (left, right) in zip((5, 8), (masks[:2], masks[2:]), strict=True):
        by_hidden = {}
        for start, hidden, end, file, page in frames[size]:
            if exact_left and errors(left, start):
                continue
            cost = len(errors(left, start)) + len(errors(right, end))
            record = cost, start, end, file, page
            if hidden not in by_hidden or record < by_hidden[hidden]:
                by_hidden[hidden] = record
        best.append(by_hidden)
    first, second = best
    ranks = sorted((first[h][0] + second[h][0], h) for h in first.keys() & second.keys())
    print("exact left", exact_left, "shared tokens", len(ranks), ranks[:6])
    for cost, h in ranks:
        if cost != ranks[0][0]:
            break
        print("best", h, first[h], second[h])


def main(paths):
    for omit in (False, True):
        names, frames = collect(paths, omit)
        print("omit XLVII heading", omit, "nine letters", sum(names.values()), len(names))
        print("frames", {k: len(v) for k, v in frames.items()})
        print("forms", {w: names[w] for w in ("hernandos", "hernandes", "fernandes", "ternandes")})
        for field, face, parts in masks():
            a, b, c, d = parts
            print(field, face, a, b, c, d)
            ranks = sorted((len(errors(b, w)) + len(errors(d, w)), w) for w in names)
            print("common word", ranks[:6])
            for left, right in ((a, b), (c, d)):
                results = sorted((len(errors(left, start)) + len(errors(right, end)),
                                  start, hidden, end, file, page)
                                 for start, hidden, end, file, page in frames[len(left)])
                print("separate", left, [r for r in results if r[0] == results[0][0]])
            paired(frames, parts)
            paired(frames, parts, exact_left=True)


if __name__ == "__main__":
    if {Path(p).name for p in sys.argv[1:]} != {f"{i:02}.txt" for i in range(1, 18)} or len(sys.argv) != 18:
        sys.exit("Supply Somoza I–XVII as 01.txt through 17.txt")
    main([Path(p) for p in sys.argv[1:]])
