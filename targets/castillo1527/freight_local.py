"""Check fletes hasta against f. 179r and regional volumes."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def pairs(path):
    pages = Path(path).read_text(encoding="utf8").lower().split("\f")
    found = defaultdict(set)
    counts = Counter()
    for i, text in enumerate(pages, 1):
        counts.update(re.findall(r"\bfle[iy]?tes?\b", text))
        for m in re.finditer(r"(?<!\w)(?=([^\W\d_]+)\s+([^\W\d_]+)\b)", text):
            a, b = m.groups()
            if len(a)+len(b) in (10, 11):
                found[a+" "+b].add(i)
    print(Path(path).name, counts, "fletes hasta", sorted(found.get("fletes hasta", [])))
    return found


def conflicts(mask, phrase):
    text = normalize(phrase.replace(" ", ""))
    positions = list(range(145, 156))
    if len(text) == 10:
        positions.remove(148)
    return tuple(i for i, c in zip(positions, text, strict=True) if mask[i-145] not in ("?", c))


def main(paths):
    forms = set()
    for p in paths:
        forms.update(pairs(p))
    print("Pooled two-word types:", Counter(len(s)-1 for s in forms))
    words = rows("word_alignment.tsv")
    for field in ("cipher_groups", "reviewed_groups"):
        signs = [s.lstrip("?") for line in rows("decipherment.tsv") for s in line[field].split()]
        for face in ("179r", "179v"):
            train = [w for w in words if w["from"].startswith(face) and w["status"] == "read"
                     and (int(w["last"]) < 137 or int(w["first"]) > 277)]
            mask, counts = pattern_at(signs, sign_evidence(signs, train), 145, 155)
            types = {normalize(w["reading"]) for w in train
                     if signs[149] in signs[int(w["first"])-1:int(w["last"])]}
            print(field, face, mask, "at 150:", counts[5], sorted(types))
            for phrase in ("fletes hasta", "fleyte hasta", "fleytes asta", "flete hasta", "fletes asta"):
                print(phrase, conflicts(mask, phrase))
            if field == "reviewed_groups":
                print("Exact pairs:", sorted(s for s in forms if not conflicts(mask, s)))
                unit = next(w for w in words if w["first"] == "193")
                assert signs[148] == signs[192] and mask[4] == "?"
                # Conditional only. The accepted-word filter excludes the proposed unit.
                unit_value = normalize(unit["reading"])[0]
                assert unit_value == "t"
                for value in ("?", unit_value):
                    probe = mask[:4] + value + mask[5:]
                    near = {s: sites for s in sorted(forms)
                            if len(sites := conflicts(probe, s)) == 1}
                    print(probe, "one conflict:", near)


if __name__ == "__main__":
    main(sys.argv[1:])
