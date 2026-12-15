"""Replay single omissions against page-local words and their right neighbours."""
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
            train = [w for w in rows("word_alignment.tsv") if w["from"].startswith(face)
                     and w["to"].startswith(face)
                     and (int(w["last"]) < 321 or int(w["first"]) > 345)]
            mask = pattern_at(signs, sign_evidence(signs, train), 329, 345)[0]
            print(field, face, mask)
            yield mask


def pages(path):
    raw = path.read_text(encoding="utf8")
    if len(path.stem) == 5:
        begin, = re.finditer(r"^\*\*\* START OF .*\n", raw, re.M)
        end, = re.finditer(r"^\*\*\* END OF ", raw, re.M)
        yield 0, raw[begin.end():end.start()]
    else:
        for page, body in enumerate(raw.split("\f"), 1):
            if path.stem == "01" and 232 <= page <= 235:
                continue
            yield page, re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", body)


NEXT = re.compile(r"\s+([a-z]+)\b")


def count(paths):
    words = Counter()
    pairs = defaultdict(Counter)
    for path in paths:
        for page, body in pages(path):
            text = normalize(body)
            for m in re.finditer(r"\b[a-z]+\b", text):
                word = m[0]
                if len(word) < 4:
                    continue
                words[word] += 1
                following = NEXT.match(text, m.end())
                if following:
                    pairs[following[1]][word] += 1
                    if (word == "hablamos" and page) or (following[1] == "que" and re.fullmatch("h..l.mos", word)):
                        print(path.stem, page, text[m.start():m.end()+48].replace("\n", " "))
    return words, pairs


def cuts(word):
    return {word[:j]+word[j+1:] for j in range(len(word))}


def controls(words, pairs, hidden):
    spans = rows("word_alignment.tsv")
    tests = []
    for a, b in zip(spans, spans[1:]):
        if a["status"] == b["status"] == "read" and int(a["last"])+1 == int(b["first"]):
            word = normalize(a["reading"])
            if len(word) >= 4:
                for cut in sorted(cuts(word)):
                    if hidden:
                        cut = cut[:2] + "?" + cut[3:]
                    tests.append((cut, word, normalize(b["reading"])))
    for use_pair in (False, True):
        score = Counter()
        for cut, word, after in tests:
            pool = pairs[after] if use_pair else words
            options = set()
            for plain in ([cut] if not hidden else [cut.replace("?", c) for c in "abcdefghijklmnopqrstuvwxyz"]):
                for i in range(len(plain)+1):
                    for letter in "abcdefghijklmnopqrstuvwxyz":
                        guess = plain[:i]+letter+plain[i:]
                        if guess in pool:
                            options.add(guess)
            if len(options) == 1:
                score["correct" if word in options else "wrong"] += 1
                if word not in options:
                    print("miss", cut, word, next(iter(options)), after)
            else:
                score["many" if options else "none"] += 1
        print("hidden", hidden, "pair", use_pair, len(tests), score)


if __name__ == "__main__":
    targets = sorted(set(masks()))
    if len(sys.argv) > 1:
        words, pairs = count(map(Path, sys.argv[1:]))
        for mask in targets:
            assert mask[7:10] == "que"
            fits = re.compile(mask[:7].replace("?", ".")).fullmatch
            for pool in (words, pairs["que"]):
                print(mask[:7], "unchanged", {w:n for w,n in pool.items() if fits(w)},
                      "insert", {w:n for w,n in pool.items()
                                 if len(w) == 8 and any(map(fits, cuts(w)))})
        for hidden in (False, True):
            controls(words, pairs, hidden)
