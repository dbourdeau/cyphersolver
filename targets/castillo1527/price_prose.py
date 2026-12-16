"""Compare 202–221 to regional prose, allowing any text before pesos."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    words = rows("word_alignment.tsv")
    exclude = {normalize(w["reading"]) for w in words if 205 <= int(w["first"]) <= 231}
    for field, strict in (("cipher_groups", False), ("reviewed_groups", False),
                          ("reviewed_groups", True)):
        signs = " ".join(w[field] for w in rows("decipherment.tsv")).replace("?", "").split()
        for face in ("179r", "179v"):
            train = [w for w in words
                     if w["from"].startswith(face) and w["to"].startswith(face)
                     and (not strict or normalize(w["reading"]) not in exclude)
                     and (int(w["first"]) > 277 or int(w["last"]) < 137)]
            mask = pattern_at(signs, sign_evidence(signs, train), 202, 231)[0]
            print(field, face, "exclude price words", strict, mask)
            assert mask.endswith("pesosdeoro")
            yield mask[:-10]


def conflicts(mask, text):
    return sum(c not in ("?", t) for c, t in zip(mask, text, strict=True))


def main(paths):
    queries = list(masks())
    for mask in queries:
        print("520 / 530 / 530 short", [distance(mask[3:], form) for form in
              ("quinientoseueinte", "quinientosetreinta", "quinientosetrinta")])
    if not paths:
        return
    windows = defaultdict(list)
    before = Counter()
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            words = re.findall("[a-z]+", re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", normalize(raw)))
            text = "".join(words)
            for i, w in enumerate(words):
                if i and w == "quinientos" and "pesos" in words[i+1:i+7]:
                    before[words[i-1]] += 1
                    if len(words[i-1]) == 3 and distance("sor", words[i-1]) <= 1:
                        print(path.name, page, " ".join(words[max(0, i-5):i+7]))
            for m in re.finditer("pesos", text):
                i = m.start()
                if i >= 16:
                    windows[text[max(0, i-20):i]].append((path.name, page, text.startswith("pesosdeoro", i)))
    print("prefixes", sum(before.values()), len(before), sorted((w, n) for w, n in before.items() if len(w) == 3))
    for gold in (False, True):
        samples = [w for w, sites in windows.items() for _, _, g in sites if not gold or g]
        for width in (17, 20):
            suffixes = {w[-width:] for w in samples if len(w) >= width}
            print("gold required", gold, width, sum(len(w) >= width for w in samples), len(suffixes))
            for query in queries:
                mask = query[-width:]
                scores = Counter(conflicts(mask, s) for s in suffixes)
                print(mask, sorted(scores.items())[:3])
                if scores:
                    best = min(scores)
                    for w in sorted(set(samples)):
                        if len(w) >= width and conflicts(mask, w[-width:]) == best:
                            print(w, [loc for loc in windows[w] if not gold or loc[2]])
        for query in dict.fromkeys(queries[2:]):
            mask = query[-17:]
            candidates = {w[-n:] for w in samples for n in (16, 17, 18) if len(w) >= n}
            scores = sorted((distance(mask, s), s) for s in candidates)
            print("edit", mask, len(scores), scores[:6])
    for w, sites in windows.items():
        if w.endswith(("quinientosiueinte", "quinientoseueinte", "quinientosetreinta", "quinientosetrinta")):
            print(w, sites)


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])
