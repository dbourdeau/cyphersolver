"""Test the clause after the date against unsegmented regional prose."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    for field in ("cipher_groups", "reviewed_groups"):
        signs = " ".join(r[field] for r in rows("decipherment.tsv")).replace("?", "").split()
        for face in ("179r", "179v"):
            train = [r for r in rows("word_alignment.tsv")
                     if r["from"].startswith(face) and r["to"].startswith(face)
                     and int(r["first"]) > 96 and normalize(r["reading"]) not in {"con", "harto"}]
            mask = pattern_at(signs, sign_evidence(signs, train), 73, 88)[0]
            print(field, face, mask)
            assert mask[0] == "o"
            yield mask[1:]


def controls():
    # Include positions within words. A question mark splits accepted runs.
    for face in ("179r", "179v"):
        plain = ["?"] * 606
        for w in rows("word_alignment.tsv"):
            if w["status"] == "read" and w["from"].startswith(face) and w["to"].startswith(face):
                plain[int(w["first"])-1:int(w["last"])] = normalize(w["reading"])
        for i in range(len(plain)-15):
            span = "".join(plain[i:i+16])
            if "?" not in span:
                yield i+1, span


def core(text, i):
    # Start one letter before the uncertain initial and omit 74, 85 and 87.
    return text[i+2:i+12] + text[i+13] + text[i+15]


def main(paths):
    original_r, original_v, recto, verso = masks()
    if not paths:
        return
    assert recto == "?onhartotra?a?o" and verso == "?onhartotraba?o"
    tests = list(controls())
    index = {core(s, 0): set() for _, s in tests}
    queries = list(dict.fromkeys([original_r, original_v, recto, verso, verso[:8], verso[8:]]))
    patterns = {q: re.compile("(?=(" + q.replace("?", ".") + "))") for q in queries}
    hits = defaultdict(Counter)
    spellings = Counter()
    count = 0
    left = Counter()
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            line = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", normalize(raw))
            tokens = re.findall("[a-z]+", line)
            spellings.update(t for t in tokens if re.fullmatch("traba.o", t))
            text = "".join(tokens)
            count += max(0, len(text)-14)
            for i in range(len(text)-15):
                k = core(text, i)
                if k in index:
                    index[k].add(text[i:i+16])
            for q, pattern in patterns.items():
                for m in pattern.finditer(text):
                    hits[q][m[1]] += 1
                    if q == verso:
                        left[text[max(0, m.start()-1):m.start()+15]] += 1
                        print(path.name, page, q, text[max(0, m.start()-11):m.start()+24])
    for b in (False, True):
        for preceding in (False, True):
            stats = Counter()
            for start, s in tests:
                options = {t[1:] for t in index[core(s, 0)]
                           if (not b or t[12] == s[12]) and (not preceding or t[0] == s[0])}
                if len(options) == 1:
                    correct = s[1:] in options
                    stats["right" if correct else "wrong"] += 1
                    if not correct:
                        print(b, preceding, start, s, sorted(options))
                else:
                    stats["multiple" if options else "absent"] += 1
            print("control spans", len(tests), "85 known", b, "73 known", preceding, stats)
    print("15-letter offsets", count)
    print("preceding sign", left)
    print("whole tokens", spellings)
    for q in queries:
        print(q, hits[q])


if __name__ == "__main__":
    main([Path(p) for p in sys.argv[1:]])
