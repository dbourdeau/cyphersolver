"""Withhold both voyage locations and search the regional port clauses."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import distance, normalize, pattern_at, sign_evidence
from replay import rows


def collect(paths):
    names = defaultdict(list)
    spellings = Counter()
    for n, path in enumerate(paths, 1):
        assert path.stem == f"{n:02d}"
        for page, block in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            text = " ".join(re.sub(r"-\s*\n\s*", "", block.lower()).split())
            for match in re.finditer(r"\bpuerto de ([^\W\d_]+) (que es|ques) en (\w+)\b", text):
                print(n, page, match[0])
            for match in re.finditer(r"\bpuerto de ([^\W\d_]{8,9})\b", text):
                spellings[match[1]] += 1
                name = normalize(match[1])
                names[name].append((n, page))
                if name in {"truxillo", "trujillo"}:
                    print(n, page, match[0])
            for match in re.finditer(r"\bar{1,2}i[bv]ad[oa]s?\b|\btruxillo (?:que es|ques) en\b", text):
                print(n, page, text[match.start():match.end()+45])
    assert len(paths) == 17
    print(spellings)
    return names


def test(signs, field, names, omit_traxo=False):
    # Exclude both descriptions and any accepted word that straddles a cut.
    retained = [w for w in rows("word_alignment.tsv")
                if int(w["last"]) < 37 or (88 < int(w["first"]) and int(w["last"]) < 249)
                or int(w["first"]) > 355]
    if omit_traxo:
        retained = [w for w in retained if int(w["first"]) != 238]
    for face in ("179r", "179v", "both"):
        train = [w for w in retained if face == "both" or
                 (w["from"].startswith(face) and w["to"].startswith(face))]
        key = sign_evidence(signs, train)
        mask = pattern_at(signs, key, 279, 313)[0]
        print(field, face, "omit_traxo", omit_traxo, mask)
        scores = defaultdict(list)
        for port in sorted(names):
            for link in ("quees", "ques"):
                clause = "puertode" + port + link + "enel"
                if len(clause) != 25:
                    continue
                wrong = [i for i, (a, b) in enumerate(zip(mask[10:], clause, strict=True), 289)
                         if a not in ("?", b)]
                scores[len(wrong)].append(port)
                if port in {"caballos", "trujillo", "truxillo"}:
                    print(port, link, wrong)
        print("fixed alignment", sorted(scores.items()))
        print("name costs", sorted((distance(mask[18:26], name), name)
                                   for name in names))


if __name__ == "__main__":
    ports = collect([Path(p) for p in sys.argv[1:]])
    print(len(ports), sum(map(len, ports.values())), "types and tokens")
    for field in ("cipher_groups", "reviewed_groups"):
        signs = [p.lstrip("?") for row in rows("decipherment.tsv") for p in row[field].split()]
        test(signs, field, ports)
        test(signs, field, ports, omit_traxo=True)
