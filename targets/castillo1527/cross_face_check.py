"""Read each face with sign values attested in accepted words on the other face."""
from collections import Counter

from capacity_check import normalize, outside_reading, pattern_at, sign_evidence
from replay import rows


PASSAGES = {
    "179r": ((62, 66), (69, 73), (74, 88), (145, 150), (179, 183), (186, 192), (193, 201), (205, 231), (329, 335)),
    "179v": ((386, 392), (460, 464), (467, 475), (487, 498), (574, 583),
             (584, 591), (593, 601), (602, 606)),
}


def tally(signs, training, testing, exclude_same_spelling=False):
    counts = Counter()
    evidence = sign_evidence(signs, training)
    for word in testing:
        spelling = normalize(word["reading"])
        if exclude_same_spelling:
            other_words = [w for w in training if normalize(w["reading"]) != spelling]
            evidence = sign_evidence(signs, other_words)
        pattern, _ = pattern_at(signs, evidence, int(word["first"]), int(word["last"]))
        if "?" in pattern:
            counts["incomplete"] += 1
        elif pattern == spelling:
            counts["exact"] += 1
        else:
            counts["different"] += 1
    return f"{counts['exact']} exact, {counts['incomplete']} incomplete, {counts['different']} different"


def main():
    signs = [sign for line in rows("decipherment.tsv") for sign in line["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    by_face = {
        face: [w for w in words if w["status"] == "read" and
               w["from"].startswith(face) and w["to"].startswith(face)]
        for face in PASSAGES
    }
    for source, target in (("179r", "179v"), ("179v", "179r")):
        training = by_face[source]
        testing = by_face[target]
        evidence = sign_evidence(signs, training)
        print(f"{source} to {target} with {len(training)} training words")
        print("  All training words:", tally(signs, training, testing))
        print("  Excluding the tested spelling:", tally(signs, training, testing, exclude_same_spelling=True))
        for start, end in PASSAGES[target]:
            pattern, support = pattern_at(signs, evidence, start, end)
            print(f"  {start}-{end}: {pattern}  {support}")

    print("Both faces, withholding the entire phrase around the article:")
    outside_reading(signs, words, 575, 591)

    closing_words = {"muerte", "de", "hernandes", "que", "lo"}
    evidence = sign_evidence(signs, [w for w in by_face["179r"] if normalize(w["reading"]) not in closing_words])
    print("Recto evidence after also removing the closing words:")
    for start, end in ((584, 591), (593, 601), (602, 606)):
        print(f"  {start}-{end}:", pattern_at(signs, evidence, start, end)[0])


if __name__ == "__main__":
    main()
