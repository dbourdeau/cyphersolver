"""Search all within-page offsets for signs 60–73 and comparable read spans."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def masks(words):
    for field in ("cipher_groups", "reviewed_groups"):
        signs = " ".join(w[field] for w in rows("decipherment.tsv")).replace("?", "").split()
        for face in ("179r", "179v"):
            train = [w for w in words if w["from"].startswith(face) and w["to"].startswith(face)
                     and (int(w["first"]) > 96 or int(w["last"]) < 37)
                     and normalize(w["reading"]) not in {"causa", "en", "de", "cinco"}]
            mask, counts = pattern_at(signs, sign_evidence(signs, train), 60, 73)
            print(field, face, mask, counts)
            yield mask


def control_spans(words):
    plain = ["?"] * 606
    for w in words:
        if w["status"] == "read":
            a, b = int(w["first"]), int(w["last"])
            plain[a-1:b] = normalize(w["reading"])
    for i in range(len(plain)-13):
        span = "".join(plain[i:i+14])
        if "?" not in span and not i < 365 < i+14:
            yield i+1, span


def key(text, i):
    # Shared positions of the two reviewed masks, omitting r at 71.
    return text[i+1] + text[i+3:i+5] + text[i+6:i+11] + text[i+13]


def main(paths):
    words = rows("word_alignment.tsv")
    original, back, front, weak = masks(words)
    assert weak == "?n?in?odema??o" and front == weak[:11] + "r?o"
    controls = list(control_spans(words))
    index = {key(s, 0): Counter() for _, s in controls}
    index[key(weak, 0)] = Counter()
    probes = [original, back, weak[:9], weak[:10], weak[:11], weak, front]
    for i, char in enumerate(weak):
        if char != "?":
            probes.append(weak[:i] + "?" + weak[i+1:])
    probes.append(weak[:9] + "????o")
    patterns = {m: re.compile("(?=(" + m.replace("?", ".") + "))") for m in probes}
    hits = defaultdict(Counter)
    total = 0
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            text = re.sub("[^a-z]", "", normalize(raw))
            total += max(0, len(text)-13)
            for mask, regex in patterns.items():
                for match in regex.finditer(text):
                    hits[mask][match[1]] += 1
                    if mask == weak[:9]:
                        print(path.name, page, text[match.start():match.start()+14])
            for i in range(len(text)-13):
                k = key(text, i)
                if k in index:
                    index[k][text[i:i+14]] += 1
    print("windows", total)
    for mask in probes:
        print(mask, sum(hits[mask].values()), hits[mask].most_common(12))
    assert index[key(weak, 0)] == hits[weak]
    for use_r in (False, True):
        tally = Counter()
        for start, span in controls:
            answers = [s for s in index[key(span, 0)] if not use_r or s[11] == span[11]]
            result = ("absent" if not answers else "multiple" if len(answers) > 1
                      else "right" if answers[0] == span else "wrong")
            tally[result] += 1
            if result == "wrong":
                print(start, span, answers)
        print("also supply position 71", use_r, len(controls), tally)


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])
