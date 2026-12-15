"""Find completions of the day in continuous prose without using month or word boundaries."""
from collections import Counter
from pathlib import Path
import re
import sys

from capacity_check import normalize, pattern_at, sign_evidence
from freight_pairs import records
from freight_protocols import pages
from replay import rows
from town_frames import corpus


def masks():
    for field in ("cipher_groups", "reviewed_groups"):
        signs = " ".join(w[field] for w in rows("decipherment.tsv")).replace("?", "").split()
        for face in ("179r", "179v"):
            train = [w for w in rows("word_alignment.tsv")
                     if w["from"].startswith(face) and w["to"].startswith(face)
                     and (int(w["first"]) > 96 or int(w["last"]) < 37)
                     and normalize(w["reading"]) not in {"causa", "en", "de", "cinco"}]
            mask, counts = pattern_at(signs, sign_evidence(signs, train), 60, 68)
            print(field, face, mask, counts)
            yield mask


def hits(strings, pattern, offset):
    test = re.compile("(?=(" + pattern.replace("?", ".") + "))")
    return Counter(m[1][offset:offset+5] for s in strings for m in test.finditer(s))


def controls(collections, extra):
    # Recreate the six known positions for every fully read nine-sign window.
    plain = ["?"] * 606
    for w in rows("word_alignment.tsv"):
        a, b = int(w["first"]), int(w["last"])
        if w["status"] == "read" and not (a <= 68 and b >= 60):
            plain[a-1:b] = normalize(w["reading"])
    cases = {}

    def key(s):
        return s[1] + s[3:5] + s[5 if extra else 6:9]

    for i in range(len(plain)-8):
        span = "".join(plain[i:i+9])
        if "?" not in span and not i < 365 < i+9:
            cases[i+1] = span
    by_key = {key(s): Counter() for s in cases.values()}
    sources = {k: set() for k in by_key}
    for name, texts in collections.items():
        for text in texts:
            for i in range(len(text)-8):
                k = text[i+1] + text[i+3:i+5] + text[i+(5 if extra else 6):i+9]
                if k in by_key:
                    by_key[k][text[i+2:i+7]] += 1
                    sources[k].add(name)
    results = Counter()
    repeated = Counter()
    for i, s in cases.items():
        choices = by_key[key(s)]
        result = ("absent" if not choices else "multiple" if len(choices) > 1
                  else "right" if s[2:7] in choices else "wrong")
        results[result] += 1
        if len(sources[key(s)]) >= 3:
            repeated[result] += 1
        if result == "wrong":
            print("counterexample", i, s, choices, sorted(sources[key(s)]))
    print(len(cases), results, "three or more volumes", repeated)


def main(first, second, academy, *volumes):
    a, b, c, d = masks()
    assert a == b and c == d
    collections = {}
    for name, docs in (("I", pages(Path(first), 64, 515, True)),
                       ("II", pages(Path(second), 6, 398, True)),
                       ("Academy", records(Path(academy)))):
        collections[name] = [re.sub("[^a-z]", "", normalize(text)) for text in docs.values()]
    for i, words in enumerate(corpus(volumes), 1):
        collections[f"Diaz {i}"] = ["".join(words)]
    for name, texts in collections.items():
        print(name, "initial labels", hits(texts, a, 2))
        for end in range(7, 10):
            print(name, "through", end+59, hits(texts, c[:end], 2))
        for text in texts:
            for m in re.finditer(r"(?=(.n.in.ode|.nfinco..))", text):
                print(" ", text[max(0, m.start()-6):m.start()+16])
    all_texts = sum(collections.values(), [])
    for extra in (False, True):
        print("extra letter", extra)
        controls(collections, extra)
    for i, letter in enumerate(c):
        if letter != "?":
            weakened = c[:i] + "?" + c[i+1:]
            print("omit", 60+i, weakened, hits(all_texts, weakened, 2).most_common(10))


if __name__ == "__main__":
    main(*sys.argv[1:])
