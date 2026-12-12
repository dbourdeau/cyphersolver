"""Locate the printed examples in the drawing. Run with Python 3, no corpus."""
from collections import Counter
from pathlib import Path

groups = {}
counts = Counter()
for row in Path(__file__).with_name("tr").joinpath("karabacek19.txt").read_text().splitlines():
    line, signs = row.split(maxsplit=1)
    for part, group in enumerate(signs.split("|"), 1):
        # Never match through a lacuna or across lines or marked divisions.
        if group.strip():
            tokens = group.split()
            groups[int(line), part] = tokens
            counts.update(tokens)

def locate(pattern, simplify):
    wanted = pattern.split()
    if simplify:
        wanted = [x.rstrip("+-:") for x in wanted]
    for (line, part), group in groups.items():
        for start in range(len(group) - len(wanted) + 1):
            window = group[start:start + len(wanted)]
            if simplify:
                window = [x.rstrip("+-:") for x in window]
            if window == wanted:
                yield (line, part, start + 1)

print("Recorded positions excluding gaps", sum(counts.values()) - counts["..."])
print("Uncertain positions", sum(n for x, n in counts.items() if "?" in x))
print("Sign counts", dict(sorted(counts.items())))
for pattern, reading in [
    ("Y U B A K", "زروعك"), ("O K O", "لكل"), ("Y Q+ X- O T K", "زدتلاك"),
    ("F U", "في"), ("F U Q K", "فيدك"),
]:
    print(pattern, reading, "exact", list(locate(pattern, False)),
          "marks pooled", list(locate(pattern, True)))

# The same graphic class receives different assignments in two sources.
for cup in ("ر", "ي"):
    key = dict(zip("YUBAKFQOTH", "ز" + cup + "وعكفدلاب"))
    for line, part in [(1, 2), (5, 2), (7, 2), (18, 2), (19, 1)]:
        print(cup, line, "".join(key[x] for x in groups[line, part]))
