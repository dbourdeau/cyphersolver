"""Decode the telegrams of this folder with key.tsv and compare them with the readings.

    python decode.py            write decryption_<id>.txt and print the counts
    python decode.py --check    compare only; exit 1 on a difference

A cipher word is a whole code word of the telegram. key.tsv gives the value as printed (or as written by the people of
the time) in the column value, and the grammatical forms that the printed value allows in the column forms, e.g.
Company(ies) = company | companies. A reading may use only one of these forms. A word inside [ ] in the reading is a hole.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = ['1900-09-20', '1900-10-01', '1900-10-02', '1900-10-07', '1900-10-30', '1901-01-02', '1901-01-23', '1901-01-30', '1901-04-29']


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return f.read().replace("\r", "")


def fold(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def key():
    rows = [l.split("\t") for l in read("key.tsv").split("\n") if l.strip() and not l.startswith("#")]
    return {r["code"]: r for r in (dict(zip(rows[0], x)) for x in rows[1:])}


KEY = key()


def lines(doc):
    return [l for l in read("transcription_" + doc + ".txt").split("\n") if l.strip() and not l.startswith("#")]


def tokens(doc):
    """[(token as written, row of key.tsv or None)]; None = clear word."""
    return [(t, KEY.get(fold(t))) for l in lines(doc) for t in l.split()]


def body(doc):
    return read("reading_" + doc + ".md").split("\n## Reading\n", 1)[1].split("\n## ", 1)[0]


def spans(doc):
    return re.findall("\u27e6([^\u27e7]*)\u27e7", body(doc))


def forms(row):
    return [f.strip() for f in (row["forms"] or row["value"]).split("|")] if row["value"] else []


def pairs(doc):
    """[(code word, value in the form the reading uses, text of the reading)]"""
    code = [(t, r) for t, r in tokens(doc) if r]
    sp = spans(doc)
    if len(code) != len(sp):
        raise SystemExit(f"{doc}: {len(code)} code words, {len(sp)} marked words in the reading")
    out = []
    for (t, r), s in zip(code, sp):
        fs = forms(r)
        out.append((fold(t), next((f for f in fs if fold(f) == fold(s)), fs[0] if fs else None), s))
    return out


def shown(t, r):
    """The value; [?value] when the word was corrected from the code book alone; [word] when there is no value."""
    if not r["value"]:
        return "[" + fold(t) + "]"
    alone = fold(r["printed_word"]) != fold(t) and "confirms" not in r["source"]
    return "[?" + r["value"] + "]" if alone else r["value"]


def decryption(doc):
    head = [l for l in read("transcription_" + doc + ".txt").split("\n") if l.startswith("#")][0]
    out = [head, "# Output of the key, not corrected. \u27e6 \u27e7 = value of a code word as printed in the book; [?x] = value of a word corrected from the book alone (a hole); [word] = no value (a hole). Other words are clear."]
    for l in lines(doc):
        ws = []
        for t in l.split():
            r = KEY.get(fold(t))
            ws.append(t if r is None else "\u27e6" + shown(t, r) + "\u27e7")
        out.append(" ".join(ws))
    return "\n".join(out) + "\n"


def main():
    check, bad, tot, read_n = "--check" in sys.argv, 0, 0, 0
    for doc in DOCS:
        text = decryption(doc)
        if check:
            bad += text != read("decryption_" + doc + ".txt")
        else:
            with open(os.path.join(HERE, "decryption_" + doc + ".txt"), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        ps = pairs(doc)
        holes = [c for c, _, s in ps if "[" in s]
        for c, v, s in ps:
            if "[" not in s and (v is None or fold(v) != fold(s)):
                bad += 1
                print("differs:", doc, c, v, s)
        clear = [fold(t) for t, r in tokens(doc) if r is None and fold(t)]
        rest = re.sub("\u27e6[^\u27e7]*\u27e7|\\([^)]*\\)", " ", body(doc))
        if "".join(clear) != fold(rest):
            bad += 1
            print("clear words differ:", doc)
        n = len(ps) - len(holes)
        tot += len(ps)
        read_n += n
        print(f"{doc}: {n} of {len(ps)} code words ({100 * n / len(ps):.1f}%), {len(clear)} clear words" + (", holes: " + ", ".join(holes) if holes else ""))
    print(f"all: {read_n} of {tot} code words ({100 * read_n / tot:.1f}%)")
    print("result:", "differs" if bad else "ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
