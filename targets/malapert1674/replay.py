"""Adapter for docs/_replay.py for malapert1674."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = True
SOURCES = {"key": ["key.tsv"], "transcription": ["transcription.txt"], "reading": ["reading_nl.md"]}

def mechanical():
    K = _d.load_key()
    words = _d.parse_words()
    rd = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    rwords = re.findall(r"\*([^*]+)\*", rd)
    out = []
    for (lid, nums), rw in zip(words, rwords):
        if "[" in rw:
            out.append([("-".join(nums), None)])
        else:
            out.append([(n, K[n]) for n in nums if K[n]])
    return [("1674-06-05", out)]

def reading():
    rd = open(os.path.join(HERE, "reading_nl.md"), encoding="utf-8").read().split("\n---\n", 1)[1]
    rwords = re.findall(r"\*([^*]+)\*", rd)
    return {"1674-06-05": " ".join("#" if "[" in w else w for w in rwords)}
