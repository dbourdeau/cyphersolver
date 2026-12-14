"""Compare the old and image-adjudicated figures in the fixed name window."""
from pathlib import Path
import importlib.util
import random

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("baseline", HERE / "replay.py")
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)


def load_secondary():
    evidence = {}
    for name, column, grade in [
        ("hong_t331.tsv", "reading", {"C", "P"}),
        ("hong_h1.tsv", "char", {"A", "B"}),
    ]:
        for row in baseline.read_table(name):
            if row["grade"] in grade and len(row[column]) == 1:
                evidence.setdefault(row["code"], set()).add(row[column])
    return {
        code: next(iter(chars)) for code, chars in evidence.items() if len(chars) == 1
    }


def measure_windows(projection, target):
    width = len(target)
    return [
        sum(x == y for x, y in zip(projection[start:start + width], target))
        for start in range(len(projection) - width + 1)
    ]


def main():
    clear = (baseline.INPUT / "sa_2199_clear.txt").read_text(encoding="utf-8").strip()
    old = baseline.groups("2199")
    target = baseline.groups("2049")
    assert old[8] == "4277"
    assert clear[8] == "章"
    assert target[34] == "4275"
    alt = old[:]
    alt[8] = "4275"
    strict = {code: char for code, (char, _) in baseline.fixed_map()[0].items()}
    secondary = load_secondary()
    expected = "二等參贊章祖申"

    for name, donor in [("retained older 7", old), ("image alternate 5", alt)]:
        mapping = {**strict, **dict(zip(donor, clear))}
        output = baseline.render(mapping, target)
        scores = measure_windows(output, expected)
        at31 = scores[30]
        elsewhere = max(score for pos, score in enumerate(scores, 1) if pos != 31)
        print(f"{name}: {sum(code in mapping for code in target)}/56 projected; "
              f"positions 31–37={output[30:37]}, {at31}/7; other-window max {elsewhere}/7")
        print(f"  projection: {output}")
        print("  exact window starts:", [pos for pos, score in enumerate(scores, 1) if score == len(expected)])
        comparison = [(code, char) for code, char in zip(donor[1:], clear[1:]) if code in secondary]
        agreements = sum(secondary[code] == char for code, char in comparison)
        print(f"  secondary Hong: {agreements}/22 exact, {len(comparison)}/22 covered")
        for code, char in comparison:
            if secondary[code] != char:
                print(f"  secondary conflict: {code} Sa={char}, Hong={secondary[code]}")
        key_order = sorted(strict)
        chars = [strict[code] for code in key_order]
        rnd = random.Random(20494275)
        null = []
        prior = dict(zip(donor, clear))
        for _ in range(4999):
            shuffled = dict(zip(key_order, rnd.sample(chars, len(chars))))
            test_text = baseline.render({**shuffled, **prior}, target)
            null.append(max(measure_windows(test_text, expected)))
        over = sum(score >= at31 for score in null)
        print(f"  shuffled strict Hong with fixed Sa witnesses: max {max(null)}/7, "
              f"{over}/4999 hit observed-or-better at any window")
    differences = [
        pos for pos, (a, b) in enumerate(zip(old, alt), 1) if a != b
    ]
    assert differences == [9]
    print("Only edited donor position:", differences[0])


if __name__ == "__main__":
    main()
