"""Test the disputed letter in Castillo's vessel name against open letter choices."""
import argparse
import re
from collections import Counter
from pathlib import Path

from capacity_check import pattern_at, sign_evidence
from loop_check import lm
from replay import rows


def contexts():
    signs = [s for row in rows("decipherment.tsv") for s in row["reviewed_groups"].split()]
    disputed = signs[181]
    training = [w for w in rows("word_alignment.tsv")
                if disputed not in signs[int(w["first"]) - 1:int(w["last"])]]
    pattern, _ = pattern_at(signs, sign_evidence(signs, training), 178, 186)
    if pattern.count("?") != 1 or pattern[4] != "?":
        raise ValueError(f"Expected one unresolved letter at position 182, got {pattern}")
    # At the proposed word boundaries, the five-letter windows reach two spaces.
    return pattern, " " + pattern[1:6] + " " + pattern[6:8]


def show_rank(name, model, pattern):
    letters = (letter for letter in model.alpha if letter != " ")
    ranked = sorted(letters, key=lambda letter: model.score(pattern.replace("?", letter)),
                    reverse=True)
    print(f"{name} {pattern!r}: {len(ranked)} letters, best {ranked[0]}, c ranks {ranked.index('c') + 1}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("regional", type=Path, help="corrected Somoza sample from regional_trial.md")
    parser.add_argument("accounts", type=Path, help="pdftotext -layout output of the 1519 fleet accounts")
    args = parser.parse_args()
    patterns = contexts()
    for name, pattern in zip(("es-golden-age-nospace", "es-golden-age"), patterns):
        show_rank(name, lm.load(name, order=5), pattern)
    for name, path in (("Somoza", args.regional), ("fleet", args.accounts)):
        text = path.read_text(encoding="utf-8")
        tokens = lm.norm(text, "early", True).split()
        matches = Counter(word for word in tokens if re.fullmatch("bar.o", word))
        after_un = Counter(word for prev, word in zip(tokens, tokens[1:])
                           if prev == "un" and re.fullmatch("bar.o", word))
        print(f"{name} whole words: {dict(matches)}, following un: {dict(after_un)}")
        samples = [(name, text)]
        if name == "Somoza":
            corrected, changes = re.subn(r"\bbarto(?= riesgo\b)", "harto", text)
            if changes:
                samples.append((f"{name} after {changes} OCR correction(s)", corrected))
        for label, sample in samples:
            for spaced, pattern in zip((False, True), patterns):
                model = lm.DenseLM.build(lm.norm(sample, "early", spaced), 5,
                                         lm.alphabet("early", spaced))
                show_rank(label, model, pattern)


if __name__ == "__main__":
    main()
