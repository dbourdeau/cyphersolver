"""Compare the two caret contexts, keeping the slash alternatives separate."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    signs = [s for line in rows("decipherment.tsv") for s in line["reviewed_groups"].split()]
    assert [i for i, s in enumerate(signs, 1) if s == "caret"] == [28, 582]
    assert signs[30] == signs[35] == "slash"
    train = [w for w in rows("word_alignment.tsv")
             if int(w["first"]) > 44 and int(w["last"]) < 575]
    key = sign_evidence(signs, train)
    for a, b in [(22, 35), (580, 591)]:
        print(a, pattern_at(signs, key, a, b)[0])


def main(paths):
    masks()
    deaths, short, full = Counter(), Counter(), Counter()
    # Insist on token boundaries around a and ?omo only in the relaxed test.
    frame = re.compile(r"(?=\ba\b((?:[^a-z]*[a-z]){1,4})[^a-z]+([a-z]omo)\b)")
    for path in paths:
        for page, raw in enumerate(path.read_text().split("\f"), 1):
            text = normalize(raw)
            stream = re.sub("[^a-z]", "", text)
            deaths.update(re.findall(r"(?=de(.a)muertede)", stream))
            for width in (2, 3, 4):
                for match in re.finditer(r"(?=sa.era(.{%d})(.omo))" % width, stream):
                    full[stream[match.start()+2], match[1], match[2]] += 1
            for match in frame.finditer(text):
                gap = re.sub("[^a-z]", "", match[1])
                short[gap, match[2]] += 1
                if gap.startswith("l") or gap in {"um", "smd"}:
                    print(path.stem, page, text[max(0, match.start()-28):match.end(2)].split())
    print("de ?a muerte de", deaths)
    print("sa?er a ... ?omo", full)
    for width in range(1, 5):
        subset = Counter({k: v for k, v in short.items() if len(k[0]) == width})
        print(width, sum(subset.values()), subset.most_common())


if __name__ == "__main__":
    main(map(Path, sys.argv[1:]))
