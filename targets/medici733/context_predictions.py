"""Measure how often matching flanks recover a classified Medici sign."""
from collections import defaultdict

from last_line import transcription


def contexts_for(sections, column, radius):
    contexts = defaultdict(list)
    for section, rows in sections.items():
        for center in range(radius, len(rows) - radius):
            window = [row[column] for row in rows[center - radius:center + radius + 1]]
            actual = window.pop(radius)
            if "?" not in window:
                contexts[tuple(window)].append((section, center, rows[center][2], actual))
    return contexts


def score(contexts, radius):
    correct = wrong = ambiguous = 0
    gaps = []
    for candidates in contexts.values():
        for section, center, ref, actual in candidates:
            support = defaultdict(list)
            for other, index, witness, value in candidates:
                if value != "?" and (section != other or abs(center - index) > 2 * radius):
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
    for label, column in (("family", 5), ("base", 6)):
        for radius in (1, 2, 3):
            correct, wrong, ambiguous, gaps = score(contexts_for(sections, column, radius), radius)
            print(label, radius, correct, wrong, ambiguous, len(gaps))
            if label == "family":
                for ref, prediction, witnesses in gaps:
                    print(f"  {ref}: {prediction} from {', '.join(witnesses)}")


if __name__ == "__main__":
    main()
