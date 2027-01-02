"""Reproduce the key application, word counts, and optional cross-letter controls."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path
import math
import random
import re
import unicodedata

HERE = Path(__file__).resolve().parent
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
RECORDS = ("R7532", "R7533")
DIVIDED = True
POLYPHONY = {'g': ['b']}
SOURCES = {"key": ["key.tsv", "key_second_value.tsv"], "transcription": ["R7532.txt", "R7533.txt"],
           "reading": ["reading_R7532.txt", "reading_R7533.txt"]}


def cipher_words(record, base=HERE):
    text = (base / f"{record}.txt").read_text(encoding="utf-8")
    return [re.findall(r"[a-z0-9]+", group) for group in text.split("/") if group.strip()]


def load_key(path=None):
    # the scored runs of 12 December 2026 keep the key they were run with
    path = path or HERE / "key.tsv"
    return dict(line.split() for line in path.read_text(encoding="utf-8").splitlines())


def decisions(record):
    return (HERE / f"reading_{record}.txt").read_text(encoding="utf-8").split()


def reading():
    return {f"{rid}.{number:02}": word for rid in RECORDS
            for number, word in enumerate(decisions(rid), 1)}


def mechanical():
    # Align each slash group separately so one omitted group does not shift its neighbours.
    key = load_key()
    return [(f"{rid}.{number:02}", [[(token, key.get(token)) for token in word]])
            for rid in RECORDS for number, word in enumerate(cipher_words(rid), 1)]


def decode(words, key):
    return " ".join("".join(key.get(token, "?") for token in word) for word in words)


def normalize(text):
    text = unicodedata.normalize("NFKD", text.lower().replace("ł", "l"))
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"[^a-z?]+", " ", text).strip()


def fourgrams(text):
    return zip(text, text[1:], text[2:], text[3:])


def language_model(corpus):
    frequencies = Counter()
    manifest = (HERE / "evidence/corpus.sha256").read_text().splitlines()
    for line in manifest:
        expected, name = line.split()
        source = corpus / name
        data = source.read_bytes()
        if sha256(data).hexdigest() != expected:
            raise ValueError(f"Corpus checksum differs: {source}")
        text = data.decode("utf-8-sig")
        texts = re.split(r"(?im)^\*\*\*.*(?:START|END).*PROJECT GUTENBERG.*$", text)
        frequencies.update(fourgrams(normalize(texts[1] if len(texts) > 2 else text)))
    total = sum(frequencies.values())
    log_floor = math.log10(0.1 / total)
    log_values = {gram: math.log10(count / total) for gram, count in frequencies.items()}

    def score(plaintext):
        values = [log_values.get(gram, log_floor) for gram in fourgrams(normalize(plaintext))]
        return sum(values) / len(values)

    return score


def controls(words, key, corpus):
    score = language_model(corpus)
    rng = random.Random(7533)
    labels = sorted(key)
    values = [key[label] for label in labels]
    observed = score(decode(words, key))
    shuffled = []
    for _ in range(999):
        rng.shuffle(values)
        shuffled.append(score(decode(words, dict(zip(labels, values)))))
    print("observed", round(observed, 6), "max_control", round(max(shuffled), 6))
    print("rank", 1 + sum(control >= observed for control in shuffled), "/", len(shuffled) + 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", choices=("working", "first", "blind"), default="working")
    parser.add_argument("--corpus", type=Path, help="Directory of the eight hashed Gutenberg files")
    args = parser.parse_args()
    base = HERE if args.version == "working" else HERE / "evidence" / f"{args.version}-frozen"
    key = load_key() if args.version == "working" else load_key(HERE / "evidence/first-frozen/key-R7532.tsv")
    for rid in RECORDS:
        words = cipher_words(rid, base)
        body = decode(words, key)
        print(rid, body)
        tokens = [token for word in words for token in word]
        print("defined", sum(token in key for token in tokens), "/", len(tokens))
        print("unknown", dict(Counter(token for token in tokens if token not in key)))
        if args.version == "working":
            expected = (HERE / f"decryption_{rid}.txt").read_text(encoding="utf-8").strip()
            assert body == expected, rid
            marks = decisions(rid)
            assert len(marks) == len(words), rid
            exact = slips = 0
            for mark, literal in zip(marks, body.split()):
                if mark == "[...]":
                    continue
                if "[" in mark:
                    slips += 1
                    continue
                # g stands for both m and b (POLYPHONY); everything else must be the table's own output
                assert len(mark) == len(literal) and all(
                    x == y or (y == "m" and x == "b") for x, y in zip(mark, literal)), (rid, mark, literal)
                exact += 1
            print("exact from the table", exact, "corrected slips, not counted", slips, "unread", marks.count("[...]"), "/", len(words))
    if args.corpus:
        controls(cipher_words("R7533", base), key, args.corpus)


if __name__ == "__main__":
    main()
