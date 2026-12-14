"""Audit the seven shared key corrections and the spellings of zèle."""
import json
from collections import Counter

from campagne import ROOT, groups
from pourra import letters, segment


def main():
    cells = "111 168 367 375 404 556 585".split()
    dudout = {}
    for line in (ROOT / "cat1388/dudout/key.tsv").read_text().splitlines():
        fields = line.split("\t")
        if fields[0] in cells:
            dudout[fields[0]] = fields[1]
    assert len(dudout) == len(cells)
    totals = Counter()
    for cat in range(1388, 1392):
        folder = ROOT if cat == 1391 else ROOT / f"cat{cat}"
        key = json.loads((folder / "key/key274.json").read_text())
        for n, row in json.loads((folder / "key/overrides.json").read_text()).items():
            key[n] = row["value"] if isinstance(row, dict) else row
        assert all(key[n] == dudout[n] for n in cells)
        table = [(n, letters(v)) for n, v in key.items() if letters(v)]
        paths = list(segment(letters("zèle"), table))
        if cat == 1391:
            print("Exact spellings of zèle", paths)
        data = list(groups(folder / "transcription.txt"))
        for i, (ref, code) in enumerate(data):
            if code in cells:
                totals[code] += 1
                window = data[max(0, i-3):i+4]
                print(cat, ref, code, " ".join(key.get(t, t) for _, t in window))
            for path in paths + [("309", "341")]:
                if tuple(t for _, t in data[i:i+len(path)]) == path:
                    print(cat, ref, path, " ".join(key[t] for t in path))
    print("Complete groups", totals, sum(totals.values()))


if __name__ == "__main__":
    main()
