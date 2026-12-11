"""Check Castillo's town list and the two surnames without using either passage for the key."""
import argparse
import gzip
import json
import re
from itertools import permutations
from pathlib import Path

from capacity_check import distance, normalize, outside_reading, pattern_at, sign_evidence
from replay import rows


def locate_towns(lines, signs, alignment):
    # The candidate names come from Pedrarias's February 1527 report and the
    # July 1528 questionnaire, and Oviedo. No verso word contributes to the key.
    names = (
        "León", "Granada", "Bruselas", "Santa María de Esperança", "Villa-Hermosa",
        "Bruxelas", "Santa María de Buena Esperanza", "San Martín de Buena Esperanza",
        "San Martín de Buena Esperança", "Santa María de la Buena Esperanza",
        "Gracias a Dios", "Buena Esperanza", "Esperança",
    )
    recto = [w for w in alignment if w["to"].startswith("179r.") and w["status"] == "read"
             and w["reading"] not in {"cabo", "Española", "Truxillo", "Honduras"}]
    evidence = sign_evidence(signs, recto)
    pattern, _ = pattern_at(signs, evidence, 1, len(signs))
    stream = list(pattern)
    for word in alignment:
        if word["status"] in {"clear", "clear-probable", "mark"}:
            for i in range(int(word["first"]) - 1, int(word["last"])):
                stream[i] = "|"
    boundary = sum(len(line["reviewed_groups"].split()) for line in lines
                   if line["folio_line"].startswith("179r."))
    print(f"Town names at any offset, using {len(recto)} recto words:")
    for name in names:
        letters = normalize(name.replace(" ", "").replace("-", ""))
        # A lookahead admits overlapping occurrences of the same name.
        probe = "(?=" + "".join(f"[{ch}?]" for ch in letters) + ")"
        hits = []
        for start, end in ((0, boundary), (boundary, len(stream))):
            face = "".join(stream[start:end])
            hits.extend(start + m.start() + 1 for m in re.finditer(probe, face))
        print(f"  {name}: {hits}")
    print("  Signs at 487–498:", pattern[486:498])


def check_office(signs, alignment, vocabulary):
    titles = ((356, 365), (550, 558))
    anchors = ((446, 453), (492, 498))  # poblados and Granada
    for exclude, spans in ((titles, titles), (titles + anchors, titles[1:])):
        words = [w for w in alignment if all(
            int(w["last"]) < first or int(w["first"]) > last for first, last in exclude
        )]
        evidence = sign_evidence(signs, words)
        print("Excluded spans:", exclude)
        for first, last in spans:
            pattern, counts = pattern_at(signs, evidence, first, last)
            # A length difference greater than one already costs more than one edit.
            near = [(distance(pattern, w), w) for w in vocabulary if abs(len(pattern) - len(w)) <= 1]
            best = min((d for d, _ in near if d <= 1), default=None)
            nearest = sorted(w for d, w in near if d == best)
            print(f"{first}-{last}: {pattern}, outside counts {counts}")
            print(f"  Nearest within one edit: {nearest}, distance {best}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, help="UTF-8 comparison text for the two office titles")
    args = parser.parse_args()
    lines = rows("decipherment.tsv")
    signs = [sign for line in lines for sign in line["reviewed_groups"].split()]
    # Exclude the first mention from the province name through both towns,
    # and the second appearance of the abbreviated name and surname.
    omitted = ((417, 498), (592, 601))
    alignment = rows("word_alignment.tsv")
    words = [
        word for word in alignment
        if all(int(word["last"]) < start or int(word["first"]) > end for start, end in omitted)
    ]
    for start, end in ((417, 425), (460, 464), (467, 475), (593, 601)):
        outside_reading(signs, words, start, end)
    # Cereceda's printed letter gives the founder both H- and F-initial spellings.
    # Change just the shared initial sign throughout the folio, keeping every
    # other decoded position (including the errors in haler and hernandos).
    name_initial = signs[467 - 1]
    print(f"All {name_initial} positions, working decode / alternative f value:")
    for word in alignment:
        start, end = int(word["first"]), int(word["last"])
        groups = signs[start - 1:end]
        if name_initial in groups:
            decoded = word["working_decode"]
            alternate = "".join("f" if sign == name_initial else letter
                                for sign, letter in zip(groups, decoded, strict=True))
            print(word["from"], decoded, alternate)

    towns = outside_reading(signs, words, 487, 498)
    for first, second in permutations(("León", "Granada", "Bruxelas"), 2):
        phrase = f"{first} e {second}"
        print(phrase, distance(towns, normalize(phrase.replace(" ", ""))))

    locate_towns(lines, signs, alignment)

    # Withhold the whole report about the towns, including its attribution.
    other_words = [w for w in alignment if int(w["last"]) < 500 or int(w["first"]) > 573]
    evidence = sign_evidence(signs, other_words)
    print("Report about the towns, positions 500–573:")
    for word in alignment:
        start, end = int(word["first"]), int(word["last"])
        if 500 <= start and end <= 573:
            pattern, counts = pattern_at(signs, evidence, start, end)
            print(f"{start}-{end}: {pattern}; other read positions per sign: {counts}")

    recto_words = [w for w in alignment if w["from"].startswith("179r.")]
    print("Town safety phrase from recto witnesses alone:")
    outside_reading(signs, recto_words, 560, 573)

    if args.corpus:
        entries = re.findall(r"[^\W\d_]+", args.corpus.read_text(encoding="utf-8"))
    else:
        lexicon = Path(__file__).resolve().parents[2] / "lang/lexicons/es.json.gz"
        with gzip.open(lexicon, "rt", encoding="utf-8") as handle:
            entries = json.load(handle)
    vocabulary = {normalize(w) for w in entries if w.isalpha()}
    print(f"Office-title comparison, {len(vocabulary)} normalized forms")
    check_office(signs, alignment, vocabulary)


if __name__ == "__main__":
    main()
