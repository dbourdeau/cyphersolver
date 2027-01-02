"""Strict read share of each letter (README Conventions, read bar), measured against the key output.

    python targets/sarzana1477/measure.py        per-letter table
    python targets/sarzana1477/measure.py -v     also every word that is not the key's output

keyB2.json is applied to transcription_R*.txt (nulls 6 and 10 give nothing); the body of reading_R*.md (title and
any "## Notes" section cut) is aligned with it by docs/_replay.py's compare(), words counted over the reading.
A word is read only when it is the key's output (u/v, i/j, i/y, case, accents folded). Holes: every word in { }
(probable or not understood), [?] and [...] (unread or lost), a word with a letter in [ ] (supplied or corrected),
and every word that departs from the key output without a mark (the readings of 15 Nov 2026 were made before the
rule that every emendation is marked; most such departures are the h/v and o/m look-alike signs).

This is not a replay adapter (no mechanical()): the readings still carry unmarked departures, listed with -v.
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs"))
import _replay as R  # noqa: E402

NULLS = {"6", "10"}
LOST = {"R5456": 1}   # a word that is one sign without a value: compare() leaves it out, it is a hole here


def body(letter):
    text = (HERE / f"reading_{letter}.md").read_text(encoding="utf-8").split("\n", 1)[1].split("\n## ")[0]
    text = re.sub(r"\{([^}]*)\}", lambda m: " ".join("{%s}" % w for w in m.group(1).split()), text)   # {a b} -> {a} {b}
    return re.sub(r"\[\?\]", "[..]", text)


def braced(text):
    """Words with a { } mark: the key's letters are kept for the alignment, the word is a hole."""
    return [w for w in text.split() if "{" in w or "}" in w]


def main():
    key = json.loads((HERE / "keyB2.json").read_text(encoding="utf-8"))
    tot = collections.Counter()
    print("letter   words  read  holes  share")
    for t in sorted(HERE.glob("transcription_R*.txt")):
        letter = t.stem.split("_")[1]
        toks = t.read_text(encoding="utf-8").split()
        words = [[(x, "" if x in NULLS else key.get(x))] for x in toks]
        text = body(letter)
        rows, W, _, _ = R.compare(letter, words, text, {}, False)
        n = sum(v for k, v in W.items() if k not in ("no-value", "added")) + LOST.get(letter, 0)
        flagged = sum(1 for r in rows if r[4] not in ("i/y", "added", "no-value") and ("{" in r[3] or "}" in r[3]))
        b = braced(text)
        read = W["exact"] + W["i/y"] - (len(b) - flagged)
        tot["n"] += n
        tot["read"] += read
        print(f"{letter:7} {n:6} {read:5} {n - read:6}  {read / n:.3f}")
        if "-v" in sys.argv:
            print("    braced:", " ".join(b))
            for r in rows:
                if r[4] not in ("i/y",):
                    print(f"    {r[2]:16} {r[3]:20} {r[4]}")
    print(f"all     {tot['n']:6} {tot['read']:5} {tot['n'] - tot['read']:6}  {tot['read'] / tot['n']:.3f}")


if __name__ == "__main__":
    main()
