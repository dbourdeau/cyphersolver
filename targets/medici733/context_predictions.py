"""Measure how often matching flanks recover a classified Medici sign."""
from collections import defaultdict

from last_line import transcription


def contexts_for(sections, column, left, right):
    contexts = defaultdict(list)
    for section, rows in sections.items():
        for center in range(left, len(rows) - right):
            window = [row[column] for row in rows[center - left:center + right + 1]]
            actual = window.pop(left)
            if "?" not in window:
                contexts[tuple(window)].append((section, center, rows[center][2], actual))
    return contexts


def score(contexts, flank_length):
    correct = wrong = ambiguous = 0
    gaps = []
    for candidates in contexts.values():
        for section, center, ref, actual in candidates:
            support = defaultdict(list)
            for other, index, witness, value in candidates:
                if value != "?" and (section != other or abs(center - index) > flank_length):
                    support[value].append(witness)
            if len(support) == 1:
                predicted, witnesses = next(iter(support.items()))
                if actual == "?":
                    gaps.append((ref, predicted, witnesses))
                elif predicted == actual:
                    correct += 1
                else:
                    wrong += 1
            elif actual != "?" and len(support) > 1:
                ambiguous += 1
    return correct, wrong, ambiguous, gaps


def main():
    sections = defaultdict(list)
    for row in transcription():
        face, line = row[:2]
        sections[face, face == "v" and int(line) >= 12].append(row)
    symmetric = ((1, 1), (2, 2), (3, 3))
    additional = ((2, 1), (1, 2), (3, 0), (0, 3))
    for label, column in (("family", 5), ("base", 6)):
        flanks = symmetric + additional if label == "family" else symmetric
        for left, right in flanks:
            contexts = contexts_for(sections, column, left, right)
            correct, wrong, ambiguous, gaps = score(contexts, left + right)
            print(label, f"{left}+{right}", correct, wrong, ambiguous, len(gaps))
            if label == "family":
                for ref, prediction, witnesses in gaps:
                    print(f"  {ref}: {prediction} from {', '.join(witnesses)}")


if __name__ == "__main__":
    main()
