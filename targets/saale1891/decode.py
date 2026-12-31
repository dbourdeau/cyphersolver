"""Apply the key to the transcriptions, count what is read, and check the files against each other.

    python decode.py            writes decryption_<date>.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading_<date>.md, prints the counts

transcription_<date>.txt: the notice as printed stands in the comment lines; below them one cipher word per line,
one sign per token. In reading_<date>.md the words in { } are clear text and [ ] marks what the key does not give."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DOCS = {"1891-01-24": "key.tsv",
        "1891-01-28": "key.tsv",
        "1891-01-29": "key.tsv",
        "1891-02-11": "key.tsv",
        "1891-02-14": "key.tsv",
        "1891-02-18": "key.tsv",
        "1891-02-19": "key.tsv",
        "1891-02-20": "key.tsv",
        "1891-02-28": "key.tsv",
        "1891-03-07": "key.tsv",
        "1891-04-12": "key.tsv",
        "1891-04-17": "key.tsv",
        "1891-04-30": "key.tsv"}   # date: key file


def load_key(fn):
    return dict(l.split("\t")[:2] for l in (H / fn).read_text(encoding="utf-8").splitlines()[1:] if l)


KEYS = {d: load_key(fn) for d, fn in DOCS.items()}


def lines(fn):
    return [l.strip() for l in (H / fn).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def value(d, t):
    """Key value of a token; a letter printed in clear between numbers stands for itself; None if there is no value."""
    v = KEYS[d].get(t)
    if v is None and t.isalpha() and all(k[0].isdigit() for k in KEYS[d]):
        return t
    return v


def cipher_words(d):
    return [l.split() for l in lines(f"transcription_{d}.txt")]


def reading_words(d):
    body = re.sub(r"\{[^}]*\}", " ", " ".join(lines(f"reading_{d}.md")))
    return [w.replace("-", "") for w in re.findall(r"[A-Za-z\[\]]+(?:-[A-Za-z\[\]]+)*", body)]


def build():
    files, pairs = {}, "# model: de-modern\n# source: transcription_<date>.txt and the key file, one cipher sign per line (decode.py)\n"
    for d in DOCS:
        files[f"decryption_{d}.txt"] = ("# Output of the key, not corrected. ? = damaged sign.\n\n"
                                        + " ".join("".join(value(d, t) or "?" for t in w) for w in cipher_words(d)) + "\n")
        pairs += f"# {d}\n"
        for w in cipher_words(d):
            for t in w:
                pairs += f"{t}\t{value(d, t) or '?'}\n"
    files["validation.tsv"] = pairs
    return files


def main():
    check = "--check" in sys.argv
    for fn, content in build().items():
        if not check:
            (H / fn).write_text(content, encoding="utf-8", newline="\n")
        elif (H / fn).read_text(encoding="utf-8") != content:
            sys.exit(f"MISMATCH: {fn}")
    W = O = N = 0
    for d in DOCS:
        cw, rw = cipher_words(d), reading_words(d)
        if len(cw) != len(rw):
            sys.exit(f"{d}: {len(cw)} cipher words, {len(rw)} reading words")
        ok = 0
        for w, r in zip(cw, rw):
            dec = "".join(value(d, t) or "?" for t in w)
            if "[" in r:
                continue
            if dec != r.lower().replace("j", "i"):
                sys.exit(f"{d}: unmarked difference {dec} / {r}")
            ok += 1
        n = sum(map(len, cw))
        print(f"  {d}: {ok} of {len(cw)} words, {n} cipher signs")
        W += len(cw); O += ok; N += n
    print(f"TOTAL: {O} of {W} cipher words ({100 * O / W:.1f}%), {N} cipher signs")
    if check:
        print("OK: decryptions, validation.tsv and readings agree with the key.")


if __name__ == "__main__":
    main()
