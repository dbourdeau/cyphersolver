"""Additional retrospective comparisons on the same six Falces transcriptions."""
from collections import Counter, defaultdict
from random import Random
from statistics import median

from compare import DATES, ROOT, decode, distance, load_key, need, normalize, read_groups, report, table

SEED = 16790205
DRAWS = 999


def score(cells, ref, placeholders=False):
    text = "".join("?" if placeholders and v == "?" else normalize(v) for v in cells)
    edits = distance(text, ref)
    return 1 - edits / max(len(text), len(ref)), len(text), edits


def shuffled(classes, key, rng):
    # Rejection sampling on each class preserves repeated values (homophones).
    result = key.copy()
    for codes in classes.values():
        values = [key[c] for c in codes]
        need(max(Counter(values).values()) * 2 <= len(values), "No derangement")
        for _ in range(10000):
            rng.shuffle(values)
            if all(v != key[c] for c, v in zip(codes, values)):
                result.update(zip(codes, values))
                break
        else:
            raise ValueError("Reroll limit reached")
    return result


def saved(name):
    rows = {}
    for line in (ROOT / name).read_text(encoding="utf-8").splitlines():
        label, *tokens = line.split()
        rows[label] = tokens
    return rows


def main():
    key, repeated = load_key()
    feb = DATES[-1]
    groups = saved("february-original.txt")
    period = (ROOT / "texts" / feb / "period.txt").read_text(encoding="utf-8")
    ref = normalize(period)
    revised = read_groups(feb)
    opus = saved("february-opus.txt")
    for version in (revised, opus):
        need(list(version) == list(groups) and all(len(version[l]) == len(groups[l])
             for l in groups), "Different February line or slot counts")
    for name, version in (("Revised", revised), ("Opus", opus)):
        report(name, decode(version, key), period)
        report(name + " recurring", decode(version, repeated), period)
        report(name + " masked", decode(version, key, mask=True), period)
        unknown = {l: row.copy() for l, row in version.items()}
        for line, idx in (("f.269v.L17", 5), ("f.269v.L18", 1)):
            need(unknown[line][idx] == "~8", "Expected barred 8")
            unknown[line][idx] = "[?]"
        report(name + " bars unknown", decode(unknown, key), period)
    opus["f.269v.L18"][1] = "8"
    report("Opus with original bar rule", decode(opus, key), period)
    print("Original transcription and original conventions from here on")
    report("Original", decode(groups, key), period)
    report("Original recurring", decode(groups, repeated), period)
    report("Original masked", decode(groups, key, mask=True), period)
    tokens = [s for line in groups.values() for s in line if not s.startswith("~")]
    codes = [s.rstrip("?") for s in tokens]
    used = set(codes) & key.keys()
    print(f"{len(used)} distinct assigned February signs, "
          f"{len(used - repeated.keys())} from one dispatch")
    values = [key.get(c, "?") for c in codes]
    observed = score(values, ref)[0]
    agreement, size, edits = score(values, ref, placeholders=True)
    print(f"One literal ? per unknown  {edits} edits over max({size}, {len(ref)})  {agreement:.2%}")

    # Change one assumption at a time. Keep the historical outputs intact.
    for line, slot, original, alternative in [
        ("f.269r.L01", 4, "402?", "[?]"),
        ("f.269v.L11", 10, "147?", "143"),
        ("f.269v.L18", 2, "8", "~8"),
    ]:
        changed = {label: row.copy() for label, row in groups.items()}
        need(changed[line][slot - 1] == original, f"Expected {original} at {line}.{slot}")
        changed[line][slot - 1] = alternative
        report(f"{line}.{slot} as {alternative}", decode(changed, key), period)
    need("157" not in codes, "Check February for 157")
    without = {c: v for c, v in key.items() if c != "157"}
    report("Withhold 157", decode(groups, without), period)

    exclusions = table("excluded.tsv")
    dates = defaultdict(set)
    for d in DATES[:-1]:
        for row in read_groups(d).values():
            for s in row:
                if "?" not in s and not s.startswith("~"):
                    dates[s].add(d)
    restored = {c: v for c, v in key.items() if len(dates[c]) >= 2}
    print(f"Restoring {len(exclusions)} count exclusions adds to recurring set:",
          sorted(restored.keys() - repeated.keys()))
    report("Restored recurring set", decode(groups, restored), period)

    classes = defaultdict(list)
    for row in table("key.tsv"):
        if row["code"] in used:
            classes[row["category"]].append(row["code"])
    need(set(classes) == {"letter", "syllable", "word"}, "Unexpected classes")
    print("Moved signs per draw", {k: len(v) for k, v in classes.items()})
    rng = Random(SEED)
    results = []
    for _ in range(DRAWS):
        other = shuffled(classes, key, rng)
        results.append(score([other.get(c, "?") for c in codes], ref)[0])
    print(f"Seed {SEED}, {DRAWS} shuffles, min {min(results):.2%}, "
          f"median {median(results):.2%}, max {max(results):.2%}, "
          f"{sum(x >= observed for x in results)} at or above {observed:.2%}")


if __name__ == "__main__":
    main()
