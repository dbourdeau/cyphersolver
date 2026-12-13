"""Compare the damaged f.147v.9 with undamaged groups from the same key."""
import json
import unicodedata

from campagne import ROOT, groups


def letters(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalpha())


def segment(text, cells):
    if not text:
        yield ()
        return
    for number, value in cells:
        if text.startswith(value):
            for tail in segment(text[len(value):], cells):
                yield (number,) + tail


def main():
    key = json.loads((ROOT / "key/key274.json").read_text())
    for k, row in json.loads((ROOT / "key/overrides.json").read_text()).items():
        key[k] = row["value"] if isinstance(row, dict) else row
    cells = [(k, letters(v)) for k, v in key.items() if letters(v)]
    data = {}
    for cat in range(1388, 1392):
        folder = ROOT if cat == 1391 else ROOT / ("cat" + str(cat))
        data[cat] = list(groups(folder / "transcription.txt"))
    line = dict(data[1391])
    prefix = [line[f"f147v.9.{i}"] for i in range(7, 11)]
    assert prefix == ["144", "653", "51", "5~"]
    print("Observed", prefix, [key[k] for k in prefix[:-1]])
    assert key["51"] == "t"
    for reading in ("tenir", "t-il", "t-il être", "t-il tenir", "t-elle être", "t-on être"):
        all_paths = [("51",) + p for p in segment(letters(reading)[1:], cells)]
        keep = [p for p in all_paths if len(p) > 1 and p[1].startswith(prefix[-1][:-1])]
        print(reading, len(all_paths), "spellings after fixed 51,", len(keep), "fit 5~")
        if keep:
            shortest = min(len(p) for p in keep)
            print("  shortest", [p for p in keep if len(p) == shortest])
        if reading == "tenir":
            print("  second groups", sorted({p[1] for p in all_paths}))
    # Locations are line and token positions in the working transcriptions.
    for sequence in ("653 51 565", "163 67 471 65 322 132", "144 653 107 400 271", "565 69"):
        pattern = sequence.split()
        print(sequence, [key[k] for k in pattern])
        for cat, stream in data.items():
            for i, (ref, _) in enumerate(stream):
                window = stream[i:i+len(pattern)]
                if [t for _, t in window] == pattern:
                    print(" ", cat, ref, "to", window[-1][0])


if __name__ == "__main__":
    main()
