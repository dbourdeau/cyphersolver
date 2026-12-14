"""Search both sides of sign 151 without assuming a space before or after it."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).replace("?", "").split()
    assert signs[148] == signs[192] == "smallM"
    for face in ("179r", "179v"):
        train = [w for w in rows("word_alignment.tsv")
                 if w["from"].startswith(face) and w["to"].startswith(face)
                 and (int(w["last"]) < 137 or int(w["first"]) > 277)]
        mask = pattern_at(signs, sign_evidence(signs, train), 145, 165)[0]
        print(face, mask)
        yield mask


def main(paths):
    front, back = masks()
    assert back[4:14] == "?e?asta?ue"
    if not paths:
        return
    # Conditional t at 149 from the capacity, q at 156 from the reading que.
    tests = {front[4:14], back[4:14], "te?asta?ue", "te?astaque", "te?astaquet",
             "te?astaqueto", "te?astaquetomamos", back[:14], back[:3]+back[4:14],
             front[4:15], front[4:16], back[4:15], back[4:16], "te?asta?uet", "te?asta?ueto"}
    regexes = {m: re.compile("(?=(" + m.replace("?", ".") + "))") for m in sorted(tests)}
    hits = {m: Counter() for m in regexes}
    spellings = Counter()
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            line = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", normalize(raw))
            spellings.update(re.findall(r"\b([fhb]?asta)\s+que\b", line))
            text = re.sub("[^a-z]", "", line)
            for m, pattern in regexes.items():
                for match in pattern.finditer(text):
                    hits[m][match[1]] += 1
                    if m in ("te?asta?ue", back[4:15], front[4:15]):
                        i = match.start()
                        print(path.name, page, m, text[max(0,i-16):i], match[1], text[i+len(m):i+25])
    print("words", spellings)
    for m, counts in hits.items():
        print(m, sum(counts.values()), counts)


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])
