"""Exploratory checks on the posted signs only. No changes to the key or reading."""
from collections import Counter
from itertools import product

from replay import check, load_cipher, load_key, table


def run():
    cipher, key = load_cipher(), load_key()
    shape = {r["signe"]: r["forme"] for r in table("key.csv")}
    # Keep every position fixed. Shuffle just the double-dot shapes within each row.
    pairs = matches = 0
    expected = 0.0
    for i in range(1, 10):
        row = cipher[str(i)]
        counts = Counter(shape[s] for s in row if key[s] == "·")
        for left, right in zip(row, row[1:]):
            if key[left] == "·" and key[right] != "·":
                pairs += 1
                matches += shape[left] == shape[right]
                expected += counts[shape[right]] / sum(counts.values())
    check((matches, pairs) == (12, 53), "Repeated outlines")
    print(f"Same outline before a letter: {matches}/{pairs}, expected {expected:.2f} within rows.")

    # F.3 and F.5 were selected after inspection. Vary only the dot count at
    # each of those two places. Keep F.1 and the rest of the line fixed.
    row = cipher["6"]
    options = [[s for s in key if shape[s] == shape[row[i]]] for i in (2, 4)]
    trials = []
    for u, v in product(*options):
        trial = row.copy()
        trial[2], trial[4] = u, v
        title = "".join(key[s] for s in trial[2:14] if key[s] != "·")
        trials.append(title)
    check(len(trials) == 9 and trials.count("COUNTESS") == 1, "F title")
    print("F.3 and F.5 with fixed outlines:", ", ".join(sorted(trials)))
    print("These alternatives do not determine the marks on the photograph.")


if __name__ == "__main__":
    run()
