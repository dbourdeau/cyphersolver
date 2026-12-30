#!/usr/bin/env python3
"""Second count for 1708oct16: clerk's slips whose word stands in the clear minute.

count.py stays the count by the key alone. This script takes the holes of that
count one by one and looks for the whole word in the clear draft minute of the
same resolution (1708oct16_clear_copy.txt, NA inv. 683 scan 0160). A hole counts
only if the word stands there at the aligned place and both neighbouring words
of the reading are its direct neighbours in the minute too. A word given by the
key is never replaced by the minute's word. Nothing is taken from the summary
of the letter of 10 November, which is another text.

Spelling folded for the alignment: case, punctuation, ij/y, u/v, i/j, doubled
letters, na/naer, Lt./Lieutenant, van de/vande, in de/inde.

Writes minute_count.txt; --check compares with the stored file.
"""
import csv
import difflib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def body(name):
    lines = (HERE / name).read_text(encoding="utf-8").splitlines()
    return "\n".join(l for l in lines if not l.lstrip().startswith("#"))


def fold(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    word = {"lt": "lieutenant", "na": "naer"}.get(word, word)
    word = word.replace("ij", "y").replace("v", "u").replace("j", "i")
    return re.sub(r"(.)\1+", r"\1", word)


def minute_words():
    text = re.sub(r"\[.*?\]", " ", body("1708oct16_clear_copy.txt"), flags=re.S)
    out = []
    for w in text.split():
        if not re.search(r"[A-Za-z]", w):
            continue
        if out and w.strip(".,;:") == "de" and out[-1].lower() in ("van", "in"):
            out[-1] += "de"
        else:
            out.append(w)
    return out


def matcher(a, b):
    return difflib.SequenceMatcher(None, a, b, autojunk=False)


def main():
    minute = minute_words()
    mf = [fold(w) for w in minute]
    out, gained, seen, last = [], 0, 0, 0
    passages = re.findall(r"⟦(.*?)⟧", body("1708oct16_reading.md"), flags=re.S)
    for no, passage in enumerate(passages, 1):
        pw = passage.split()
        pf = [fold(w) for w in pw]
        size = len(pf) + 6
        start = max(range(last, len(mf)), key=lambda s: sum(
            m.size for m in matcher(pf, mf[s:s + size]).get_matching_blocks()))
        sm = matcher(pf, mf[start:start + size])
        at = {m.a + j: start + m.b + j for m in sm.get_matching_blocks() for j in range(m.size)}
        holes = [i for i, w in enumerate(pw) if "[" in w]
        sure = [i for i in range(len(pw)) if i not in holes]
        out.append(f"passage {no}: {len(pw)} words, {len(sure)} by the key alone, "
                   f"{sum(i in at for i in sure)} of these at the same place in the minute")
        inner = range(min(at.values()), max(at.values()) + 1)
        for op, a, b, c, d in sm.get_opcodes():
            words = " ".join(minute[start + x] for x in range(c, d) if start + x in inner)
            if op != "equal" and (a < b or words):
                out.append(f"  differs: cipher '{' '.join(pw[a:b])}' / minute '{words}'")
        for i in holes:
            ok = i in at and at.get(i - 1) == at[i] - 1 and at.get(i + 1) == at[i] + 1
            ctx = " ".join(minute[at[i] - 1:at[i] + 2]) if i in at else "-"
            out.append(f"  hole {pw[i].strip('.,;:')}: minute '{ctx}' -> {'counts' if ok else 'stays a hole'}")
            gained += ok
        last = max(at.values()) + 1
        seen += len(pw)

    total = strict = both = 0
    for doc, extra in (("1708oct16", gained), ("1708nov10", 0)):
        with open(HERE / f"{doc}_words.tsv", encoding="utf-8", newline="") as f:
            status = [r["status"] for r in csv.DictReader(f, delimiter="\t")]
        n, r = len(status), status.count("read")
        assert doc != "1708oct16" or n == seen
        out.append(f"{doc}: {r}/{n} = {r / n:.4f} by the key alone; {r + extra}/{n} = {(r + extra) / n:.4f} with the minute")
        total, strict, both = total + n, strict + r, both + r + extra
    out.append(f"both: {strict}/{total} = {strict / total:.4f} by the key alone; {both}/{total} = {both / total:.4f} with the minute")

    text = "\n".join(out) + "\n"
    dst = HERE / "minute_count.txt"
    print(text, end="")
    if "--check" in sys.argv[1:]:
        ok = dst.exists() and dst.read_text(encoding="utf-8") == text
        print("OK minute_count.txt" if ok else "MISMATCH minute_count.txt")
        sys.exit(0 if ok else 1)
    dst.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
