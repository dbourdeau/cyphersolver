"""Test whether uncertain opening letters can rescue the Milan heading."""
import gzip
import json
from pathlib import Path
from string import ascii_lowercase

HERE = Path(__file__).resolve().parent


def neighbors(text):
    yield text
    for i in range(len(text) + 1):
        if i < len(text):
            yield text[:i] + text[i + 1:]
        for letter in ascii_lowercase:
            yield text[:i] + letter + text[i:]
            if i < len(text):
                yield text[:i] + letter + text[i + 1:]


def matches(words, suffix):
    candidates = set(neighbors(suffix))
    widths = sorted({len(s) for s in candidates})
    return sorted((word, code) for word, code in words
                  if any(len(code) >= n and code[-n:] in candidates for n in widths))


def main():
    heading = (HERE / "heading_cipher.txt").read_text().strip()
    for lang in ("la", "it"):
        path = HERE.parents[1] / "lang" / "lexicons" / (lang + ".json.gz")
        with gzip.open(path, "rt", encoding="utf-8") as handle:
            lexicon = set(json.load(handle))
        for symbol in "kl":
            key = str.maketrans("aeiou", "bf" + symbol + "px")
            words = [(word, word.translate(key)) for word in lexicon]
            control = "imperator".translate(key)
            # Hide the initial and corrupt one internal consonant of the control.
            probe = control[1:4] + "z" + control[5:]
            controls = matches(words, probe)
            assert ("imperator", control) in controls
            print(lang, len(words), symbol, "control", probe, len(controls), "hits including imperator")
            for seventh in "rxt":
                suffix = heading[1:6] + seventh + heading[7:]
                print(suffix, matches(words, suffix))


if __name__ == "__main__":
    main()
