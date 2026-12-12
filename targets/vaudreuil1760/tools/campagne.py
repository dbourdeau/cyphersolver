"""Concordance of 671 and the competing readings before campagne."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def groups(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("@"):
            folio, number = line[1:], 0
        elif "|" in line and not line.startswith("#"):
            number += 1
            text = re.sub(r"\([^)]*\)", "", line)
            tokens = re.findall(r"\[[^]]*\]|\d+[?~^]*|~", text)
            for index, token in enumerate(tokens, 1):
                yield f"{folio}.{number}.{index}", token


def main():
    key = json.loads((ROOT / "key/key274.json").read_text())
    changes = json.loads((ROOT / "key/overrides.json").read_text())
    key.update({k: v["value"] if isinstance(v, dict) else v for k, v in changes.items()})
    for k in sorted(key):
        if len(k) == 3 and sum(a != b for a, b in zip("671", k)) == 1:
            print(k, key[k])
    for cat in range(1388, 1392):
        folder = ROOT if cat == 1391 else ROOT / f"cat{cat}"
        data = list(groups(folder / "transcription.txt"))
        counts = Counter()
        for i, (ref, code) in enumerate(data):
            if code not in {"2", "171", "671", "673"}:
                continue
            counts[code] += 1
            window = data[max(0, i-4):i+5]
            print(cat, ref, code, " ".join(
                f"<{key[t]}>" if loc == ref else key.get(t, t) for loc, t in window))
        print(cat, "exact tokens", dict(counts))


if __name__ == "__main__":
    main()
