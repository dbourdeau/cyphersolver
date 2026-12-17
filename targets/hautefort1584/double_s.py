"""Test single versus double s using only literal flanks and the French lexicon."""

from collections import Counter, defaultdict
import gzip
import json
import re
from code_context import BASE, streams, literal

# Index possible s and ss spellings inside words, excluding longer runs.
lex = defaultdict(Counter)
with gzip.open(BASE.parents[1] / "lang/lexicons/fr.json.gz") as f:
    for w, n in json.load(f).items():
        w = w.replace("v", "u").replace("j", "i").replace("y", "i")
        for m in re.finditer("s+", w):
            a, b = m.span()
            if a and b < len(w) and b - a <= 2:
                lex[w[:a], w[b:]][m[0]] += n

pages = defaultdict(list)
for hand, loc, sign in streams():
    pages[hand, loc[0].removesuffix("-end")].append((loc, sign))
results = Counter()
for (hand, page), rows in sorted(pages.items()):
    rows.sort(key=lambda x: x[0][1:])
    text = literal([s for _, s in rows], hand)
    for i, (loc, sign) in enumerate(rows):
        if sign not in ("A", "S", "F"):
            continue
        assert text[i] == "s"
        group = (hand + 1, sign)
        results[group, "all"] += 1
        if not (
            0 < i < len(text) - 1 and text[i - 1] in "aeiou" and text[i + 1] in "aeiou"
        ):
            continue
        results[group, "between vowels"] += 1
        left = text[:i].split("?")[-1]
        right = text[i + 1 :].split("?")[0]
        choices = []
        for a in range(1, len(left) + 1):
            for b in range(1, len(right) + 1):
                l, r = left[-a:], right[:b]
                counts = lex.get((l, r))
                if counts:
                    choices.append((a + b, l + "_" + r, counts["s"], counts["ss"]))
        length = max([c[0] for c in choices] or [0])
        keep = [c for c in choices if c[0] == length]
        votes = {("ss" if d > s else "s" if s > d else "tie") for _, _, s, d in keep}
        vote = next(iter(votes)) if len(votes) == 1 and length >= 3 else "open"
        results[group, vote] += 1
        if sign == "A" or vote == "ss":
            print(sign, *loc, vote, *(f"{w} {s}/{d}" for _, w, s, d in keep))
for group in sorted({g for g, _ in results}):
    print(
        *group,
        *(
            f"{k}={results[group, k]}"
            for k in ("all", "between vowels", "s", "ss", "tie", "open")
        ),
    )
