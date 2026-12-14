"""Reproduce the docket-offset checks and the Shanghai spacing failure."""
from pathlib import Path
import random
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from derive import EXTENSION, corrected_groups, paris_values, prior_module


def placements(groups, phrase, table):
    """Yield starts and exact hits for offsets with no mapped disagreement."""
    for offset in range(len(groups) - len(phrase) + 1):
        hits = []
        for position, char in enumerate(phrase, offset + 1):
            code = groups[position - 1]
            if char == "□" or code not in table:
                continue
            if table[code] != char:
                break
            hits.append((position, code, char))
        else:
            if hits:
                yield offset + 1, hits


def score(label, groups, phrase, table, shuffle_threshold=None):
    clean = sorted(placements(groups, phrase, table), key=lambda item: (-len(item[1]), item[0]))
    total = len(groups) - len(phrase) + 1
    print(f"{label}: {total} starts, {len(clean)} with at least one hit and no mismatch")
    print("  Best two:", clean[:2])
    if shuffle_threshold is not None:
        labels = sorted(table)
        values = [table[code] for code in labels]
        rng = random.Random(71587049)
        reached = sum(
            any(len(hits) >= shuffle_threshold for _, hits in placements(
                groups, phrase, dict(zip(labels, rng.sample(values, len(values))))
            ))
            for _ in range(4999)
        )
        print(f"  {reached}/4999 shuffles reached {shuffle_threshold} hits without mismatches at any offset")
        return clean, reached
    return clean


def main():
    hong_fixed = prior_module("replay").fixed_map()[0]
    paris_fixed = paris_values(prior_module("paris"), hong_fixed)
    hong = {code: char for code, (char, _) in hong_fixed.items()}
    paris = {code: char for code, (char, _) in paris_fixed.items() if re.fullmatch("[0-9]{4}", code)}
    anchor_map = {**hong, **paris}
    assert len(hong) == 125 and len(paris) == 54
    assert hong.keys() & {"2420", "7171", "6981", "1201"} == set()
    assert anchor_map.keys() & {"2420", "7171", "6981", "1201"} == set()

    docket = "除電農工商部外"
    groups = corrected_groups("2049")
    assert groups[8:12] == groups[47:51] == ["6253", "1201", "0839", "6500"]
    composite, shuffled = score("2049 docket, composite", groups, docket, anchor_map, 4)
    assert [(offset, len(hits)) for offset, hits in composite] == [(46, 4), (7, 3)]
    assert [hit[0] for hit in composite[0][1]] == [48, 50, 51, 52] and shuffled == 0
    for label, table, expected in (("strict Hong", hong, [(7, 1), (46, 1)]),
                                   ("Paris", paris, [(46, 3), (7, 2)])):
        clean = score(f"2049 docket, {label}", groups, docket, table)
        assert [(start, len(hits)) for start, hits in clean] == expected

    source = (EXTENSION / "shanghai_7158_body.txt").read_text(encoding="utf-8")
    shanghai = [code for line in source.splitlines() if not line.startswith("#") for code in line.split()]
    assert len(shanghai) == 79 and all(re.fullmatch("[0-9?]{4}", code) for code in shanghai)
    assert [i for i, code in enumerate(shanghai, 1) if code == "2420"] == [2, 18]
    contracted = "奉派稍遲□□美政府接待明文"
    literal = "奉派稍遲據美員稱未奉有美政府接待明文"
    same_spacing = "奉派稍遲□□□□□□□美政府接待明文"
    clean, shuffled = score("7158 contracted hypothesis", shanghai, contracted, anchor_map, 2)
    assert clean == [(17, [(23, "4833", "美"), (29, "2291", "文")])] and shuffled == 1
    probable = {22: "2842", 28: "3397"}
    rechecked = [probable.get(i, code) for i, code in enumerate(shanghai, 1)]
    clean, shuffled = score("7158 contracted hypothesis, two probable figures", rechecked, contracted, anchor_map, 3)
    assert clean == [(17, [(23, "4833", "美"), (28, "3397", "明"), (29, "2291", "文")])] and shuffled == 0
    for label, phrase in (("literal reply", literal), ("literal spacing, intervening characters masked", same_spacing)):
        assert not score(f"7158 {label}", shanghai, phrase, anchor_map)
    print("The contracted comparison is conditional; the original spacing does not align.")


if __name__ == "__main__":
    main()
