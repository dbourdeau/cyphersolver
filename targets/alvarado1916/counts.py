"""Count the cipher words and holes of each reading in this folder and check them against profile.json.

    python3 targets/<folder>/counts.py

Rule (README Conventions, "The read share counts cipher words only"): every word inside the ⟦ ⟧ cipher spans of
reading_<id>.md is one cipher word; a word touched by a square bracket (a repaired or supplied letter, a word supplied
or reconstructed) is a hole; the clear words outside the spans are not counted. A `[...]` gap is not a word: where
the gap covers cipher signs that akmathes counted as estimated words (5661, see NOTES.md), GAP_WORDS adds those
words, all of them holes; any other `[...]` has unknown extent and is not counted.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
GAP_WORDS = {}   # 5661: 25 estimated gap words until 30 Dec 2026; the merged reading (reading_5661_lasry.md) has no unmeasured gap


def measure(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    words = holes = depth = 0
    for span in re.findall(r"⟦([^⟦⟧]*)⟧", text):
        for tok in span.split():
            if tok.strip(".,;:«»“”\"'()") in ("[...]", "[…]") or not re.search(r"\w", tok):
                continue
            touched = depth > 0 or "[" in tok or "]" in tok
            depth += tok.count("[") - tok.count("]")
            words += 1
            holes += touched
    return words, holes


def main():
    profile = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    total = [0, 0]
    for t in profile["outcome"]["texts"]:
        w, h = measure((HERE / t["reading"]).read_text(encoding="utf-8"))
        extra = GAP_WORDS.get(t["doc"], 0)
        w, h = w + extra, h + extra
        if (t["cipher_words"], t["holes"]) != (w, h):
            raise SystemExit(f"{t['doc']}: profile.json records {t['cipher_words']}/{t['holes']}, counted {w}/{h}")
        if round(t["read_share"], 4) != round((w - h) / w, 4):
            raise SystemExit(f"{t['doc']}: read_share differs from the counts")
        total[0] += w
        total[1] += h
        print(f"{t['doc']}: {w - h} of {w} cipher words read, {h} holes ({(w - h) / w:.1%})"
              + (f"; {extra} of them estimated in gaps" if extra else ""))
    if round(profile["outcome"]["fraction_read"], 4) != round((total[0] - total[1]) / total[0], 4):
        raise SystemExit("outcome.fraction_read differs from the counts")
    print(f"total: {total[0] - total[1]} of {total[0]} ({(total[0] - total[1]) / total[0]:.1%}); result: ok")


if __name__ == "__main__":
    main()
