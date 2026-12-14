"""Enumerate literal phrase boundaries. No LM or inferred names enter this test."""
from itertools import combinations
from pathlib import Path


def read_rows(name):
    rows = {}
    for line in (Path(__file__).parent / name).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        label, *cells = line.split()
        assert label not in rows
        rows[label] = [c for c in cells if c != "-"]
    return rows


def partitions(groups, words):
    for cuts in combinations(range(1, len(words)), len(groups)-1):
        bounds = (0, *cuts, len(words))
        yield {g: " ".join(words[a:b]) for g, a, b in zip(groups, bounds, bounds[1:])}


if __name__ == "__main__":
    parallels = read_rows("parallels.txt")
    april = {g.rstrip("?") for row in read_rows("groups.txt").values() for g in row}
    for label, row in parallels.items():
        hits = [c for c in row if c.rstrip("?") in april]
        if hits:
            print(label, *hits)
    gloss = "do not attempt to effect my escape take care of yourself".split()
    groups = parallels["J67-Mar19"]
    assert len(set(groups)) == len(groups)
    march = parallels["B18-98"]
    assert march[-2:] == groups[4:6] and march[:2] == [groups[1], groups[4]]
    all_maps = list(partitions(groups, gloss))
    paired = [k for k in all_maps if k["128"] == "my" and k["121"] == "escape"]
    attempt = [k for k in paired if k["116"] == "attempt"]
    print("All / my escape / plus attempt:", len(all_maps), len(paired), len(attempt))
    assert (len(all_maps), len(paired), len(attempt)) == (120, 12, 3)
    for g in groups:
        print(g, sorted({k[g] for k in attempt}))
    assert not april.intersection(g.rstrip("?") for g in groups)
    for other in ("250", "450"):
        assert other not in april
