"""Compare the elapsed-time clause with two printed texts and two disjoint keys."""
from collections import defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def phrases(path):
    found = defaultdict(set)
    for page, text in enumerate(Path(path).read_text(encoding="utf8").split("\f"), 1):
        for m in re.finditer(r"(?<!\w)(?=([^\W\d_]+(?:\s+[^\W\d_]+){2})\b)", text):
            phrase = normalize("".join(m[1].split()))
            if len(phrase) == 11:
                found[phrase].add(page)
    return found


def matches(mask, text):
    return all(a in ("?", b) for a, b in zip(mask, text, strict=True))


def main(paths):
    samples = [phrases(p) for p in paths]
    target = "dosmesesque"
    for sample in samples:
        print("Three-word strings:", len(sample), "target pages:", sorted(sample.get(target, [])))
    words = rows("word_alignment.tsv")
    for field in ("cipher_groups", "reviewed_groups"):
        signs = [s.lstrip("?") for line in rows("decipherment.tsv") for s in line[field].split()]
        assert len(signs) == 606
        print(field, "same label as 346:", [i for i,s in enumerate(signs,1) if s == signs[345]])
        for start, end in ((101, 328), (278, 328), (386, 606)):
            subset = [w for w in words if w["status"] == "read"
                      and start <= int(w["first"]) and int(w["last"]) <= end]
            types = {normalize(w["reading"]) for w in subset}
            evidence = sign_evidence(signs, subset)
            stream = pattern_at(signs, evidence, 1, len(signs))[0]
            mask = stream[342:353]
            print(field, start, end, len(types), mask)
            print("Locations:", [i+1 for i in range(len(stream)-10) if matches(stream[i:i+11], target)])
            print("Fits:", [w for w in ("dos meses que", "dos veces que", "dos vezes que",
                           "dos veses que", "dos pesos que") if matches(mask, normalize(w.replace(" ", "")))])
            witnesses = [w["reading"] for w in subset
                         if signs[347] in signs[int(w["first"])-1:int(w["last"])]]
            print("Sign 348:", witnesses)
            for sample in samples:
                print("Sample matches:", sorted(s for s in sample if matches(mask, s)))
            changed = []
            for form in sorted(types):
                key = sign_evidence(signs, [w for w in subset if normalize(w["reading"]) != form])
                other = pattern_at(signs, key, 343, 353)[0]
                if other != mask:
                    changed.append((form, other))
            print("Single type deletions changing mask:", changed)


if __name__ == "__main__":
    if len(sys.argv) not in (1, 3):
        raise SystemExit("Usage: python elapsed.py [47.txt 838.txt]")
    main(sys.argv[1:])
