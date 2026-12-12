"""Check one-digit conjectures against complete neighboring groups."""
import json

from campagne import ROOT, groups


def main():
    key = json.loads((ROOT / "key/key274.json").read_text())
    for k, row in json.loads((ROOT / "key/overrides.json").read_text()).items():
        key[k] = row["value"] if isinstance(row, dict) else row
    for cat in range(1388, 1392):
        folder = ROOT if cat == 1391 else ROOT / f"cat{cat}"
        stream = list(groups(folder / "transcription.txt"))
        for i, (ref, n) in enumerate(stream):
            left = stream[i-1][1] if i else None
            right = stream[i+1][1] if i+1 < len(stream) else None
            if (n in {"141", "441", "473"} or
                    (left == "174" and right in {"544", "642"}) or
                    (left, right) == ("642", "55")):
                context = stream[max(0, i-1):i+4]
                print(ref, " ".join(t for _, t in context),
                      " ".join(key.get(t, t) for _, t in context))


if __name__ == "__main__":
    main()
