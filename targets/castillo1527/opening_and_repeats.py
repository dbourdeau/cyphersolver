"""Check the opening and paired readings against sign values from outside each passage."""
import argparse
import gzip
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def check_first_line(line, evidence, vocab):
    literal, support = pattern_at(line, evidence, 1, len(line))
    print("First 16 signs, excluding positions 1–44, sign 6 =", line[5], literal, support)
    for phrase in ("la presente es para", "las presentes para"):
        letters = phrase.replace(" ", "")
        groups = defaultdict(list)
        for pos, (sign, letter) in enumerate(zip(line, letters, strict=True), 1):
            groups[sign].append((pos, letter))
        conflicts = {s: vals for s, vals in groups.items() if len({v for _, v in vals}) > 1}
        misses = [i for i, (a, b) in enumerate(zip(literal, letters), 1) if a != "?" and a != b]
        print(phrase, "outside-key mismatches:", misses, "repeated-sign conflicts:", conflicts)

    # Derive equality constraints from the manuscript, independently of the key values.
    repeats = [(i, j) for j in range(len(line)) for i in range(j) if line[i] == line[j]]
    candidates = sorted(w for w in vocab if len(w) == 8)
    compatible = []
    distances = defaultdict(list)
    for word in candidates:
        phrase = "la" + word + "espara"
        if all(phrase[i] == phrase[j] for i, j in repeats):
            compatible.append(word)
        mismatches = sum(a != "?" and a != b for a, b in zip(literal[2:10], word, strict=True))
        distances[mismatches].append(word)
    print("Eight-letter forms:", len(candidates), "consistent with repeats:", compatible)
    if distances:
        best = min(distances)
        print("Closest to the outside-key reading:", best, distances[best])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, help="use the words in this UTF-8 text instead of the project lexicon")
    args = parser.parse_args()
    if args.corpus:
        forms = re.findall(r"[^\W\d_]+", args.corpus.read_text(encoding="utf-8"))
    else:
        lexicon = Path(__file__).resolve().parents[2] / "lang/lexicons/es.json.gz"
        with gzip.open(lexicon, "rt", encoding="utf-8") as source:
            forms = json.load(source)
    vocab = {normalize(word) for word in forms if word.isalpha()}
    words = rows("word_alignment.tsv")
    signs = [sign for line in rows("decipherment.tsv") for sign in line["reviewed_groups"].split()]
    by_start = {int(w["first"]): w for w in words}

    outside_opening = sign_evidence(signs, [w for w in words if int(w["first"]) > 44])
    check_first_line(signs[:16], outside_opening, vocab)
    alternate = signs[:16]
    alternate[5] = "18"
    check_first_line(alternate, outside_opening, vocab)
    formula = "lapresenteesparahazersabera"
    pattern, _ = pattern_at(signs, outside_opening, 1, len(formula))
    print("Longer formula:", formula, "outside-key reading:", pattern)
    for start, end in ((28, 31), (32, 35), (33, 36), (37, 44)):
        print("Opening", start, end, pattern_at(signs, outside_opening, start, end))

    for starts in ((52, 321), (431, 533), (356, 550), (467, 593)):
        evidence = sign_evidence(signs, [w for w in words if int(w["first"]) not in starts])
        patterns = [pattern_at(signs, evidence, i, int(by_start[i]["last"]))[0] for i in starts]
        print(starts, *patterns)
        # A length difference alone contributes that many edits to the distance.
        # Start with candidates within two edits in length of either occurrence.
        candidates = {word for word in vocab if any(abs(len(word) - len(p)) <= 2 for p in patterns)}
        scores = {w: tuple(distance(p, w) for p in patterns) for w in candidates}
        for name, costs in (("first", {w: a for w, (a, b) in scores.items()}),
                            ("second", {w: b for w, (a, b) in scores.items()}),
                            ("both", {w: a + b for w, (a, b) in scores.items()})):
            best = min(costs.values())
            # No omitted candidate can tie this result (>=3 per occurrence).
            assert best < (6 if name == "both" else 3)
            print(name, best, sorted(w for w, cost in costs.items() if cost == best))

    verso_words = [w for w in words if w["from"].startswith("179v")]
    arrival, counts = pattern_at(signs, sign_evidence(signs, verso_words), 329, 335)
    # Test every dictionary form obtainable by inserting one letter into the seven witnessed letters.
    inserts = sorted(w for w in vocab if len(w) == len(arrival) + 1
                     and any(w[:i] + w[i + 1:] == arrival for i in range(len(w))))
    print("Arrival verb, verso evidence:", arrival, counts, "one inserted letter:", inserts)

    outside_towns = [w for w in words if int(w["last"]) < 417 or int(w["first"]) > 498]
    verb, counts = pattern_at(signs, sign_evidence(signs, outside_towns), 460, 464)
    spelling = re.compile(verb.replace("?", "."))
    matches = sorted(w for w in vocab if spelling.fullmatch(w))
    print("Settlement verb, positions 460–464:", verb, counts, matches)
    if args.corpus:
        tokens = [normalize(w) for w in forms]
        pairs = Counter((a, b) for a, b in zip(tokens, tokens[1:])
                        if spelling.fullmatch(a + b))
        print("Matching consecutive word pairs in the text layer:", sorted(pairs.items()))

    checked = repeated = 0
    for w in words:
        if w["status"] not in ("read", "probable"):
            continue
        letters = normalize(w["reading"])
        span = signs[int(w["first"]) - 1:int(w["last"])]
        if not letters.isalpha() or len(span) != len(letters):
            continue
        checked += 1
        repeated += len(set(span)) != len(span)
        assigned = defaultdict(set)
        for sign, letter in zip(span, letters):
            assigned[sign].add(letter)
        for sign, values in assigned.items():
            if len(values) > 1:
                print("Within-word conflict:", w["first"], w["reading"], sign, sorted(values))
    print("Equal-length readings:", checked, "with repeated signs:", repeated)


if __name__ == "__main__":
    main()
