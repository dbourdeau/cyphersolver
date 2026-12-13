"""Compare possible encodings of îles at f.148r.23 with the written pair."""
import json
from collections import Counter

from campagne import ROOT, groups
from pourra import letters, segment


def main():
    key = json.loads((ROOT / "key/key274.json").read_text())
    for k, row in json.loads((ROOT / "key/overrides.json").read_text()).items():
        key[k] = row["value"] if isinstance(row, dict) else row
    cells = [(n, letters(v)) for n, v in key.items() if letters(v)]
    observed = dict(groups(ROOT / "transcription.txt"))
    pair = tuple(observed[f"f148r.23.{i}"] for i in (3, 4))
    print("Manuscript", pair, [key[n] for n in pair])
    for word in ("îles", "isles", "alliées"):
        for codes in segment(letters(word), cells):
            if len(codes) != 2:
                continue
            # Keep the boundary between the two numeric groups fixed.
            costs = []
            for a, b in zip(codes, pair):
                costs.append(sum(x != y for x, y in zip(a, b)) if len(a) == len(b) else None)
            print(word, codes, "digit substitutions", sum(costs) if None not in costs else "unequal widths")
    print("All one-digit changes in the first group, leaving the second fixed")
    for n, value in key.items():
        if len(n) == len(pair[0]) and sum(x != y for x, y in zip(n, pair[0])) == 1:
            print(n, value, key[pair[1]])
    for cat in range(1388, 1392):
        folder = ROOT if cat == 1391 else ROOT / ("cat" + str(cat))
        stream = list(groups(folder / "transcription.txt"))
        counts = Counter()
        for i, (ref, code) in enumerate(stream):
            if code not in {"95", "565", "665", "123"}:
                continue
            counts[code] += 1
            context = stream[max(0, i-3):i+4]
            print(cat, ref, code, " ".join(
                f"<{key[t]}>" if loc == ref else key.get(t, t) for loc, t in context))
        print(cat, "exact groups", dict(counts))


if __name__ == "__main__":
    main()
