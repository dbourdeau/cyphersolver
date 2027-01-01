"""The notices added on 31 December 2026: apply their keys to the transcriptions, count what is read, and check the files against each other.

    python decode_b.py            writes decryption_<id>.txt and validation_b.tsv
    python decode_b.py --check    rebuilds and compares both, checks reading_<id>.md, prints the counts

transcription_<id>.txt: the notice as printed stands in the comment lines; below them one cipher word per line,
one sign per token ("_" is a lost sign). In reading_<id>.md the words in { } are clear text, ( ) fills out what the
writer cut short and [ ] marks what the key does not give for the signs as printed."""
import itertools
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DOCS = {   # id: key file
    "1867-03-15": "key_b.tsv",
    "1867-04-27": "key_b.tsv",
    "1867-05-13": "key_b.tsv",
    "1867-07-21": "key_b.tsv",
    "1867-08-15": "key_b.tsv",
    "1867-09-17": "key_b.tsv",
    "1867-09-18": "key_b.tsv",
    "1867-09-22": "key_b.tsv",
    "1867-09-28": "key_b.tsv",
    "1867-10-05": "key_b.tsv",
    "1867-10-13": "key_b.tsv",
    "1867-11-09": "key_b.tsv",
    "1867-11-27": "key_b.tsv",
    "1868-01-02": "key_b.tsv",
    "1868-01-22": "key_b.tsv",
    "1868-04-18": "key_b.tsv",
    "1868-04-30": "key_b.tsv",
    "1868-05-04": "key_b.tsv",
    "1868-05-06": "key_b.tsv",
    "1868-05-08": "key_b.tsv",
    "1868-05-09": "key_b.tsv",
    "1868-05-18": "key_b.tsv",
    "1868-05-30": "key_b.tsv",
    "1868-06-04": "key_b.tsv",
    "1868-06-12": "key_b.tsv",
    "1868-06-21": "key_b.tsv",
    "1868-07-05": "key_b.tsv",
    "1868-07-16": "key_b.tsv",
    "1868-07-25": "key_b.tsv",
    "1868-08-05": "key_b.tsv",
    "1868-08-07": "key_b.tsv",
    "1868-09-02": "key_b.tsv",
    "1868-09-12": "key_b.tsv",
    "1868-10-01": "key_b.tsv",
    "1868-10-21": "key_b.tsv",
    "1868-11-10": "key_b.tsv",
    "1868-11-27": "key_b.tsv",
    "1868-12-18": "key_b.tsv",
    "1868-12-31": "key_b.tsv",
    "1867-03-19": "key_b.tsv",
    "1867-04-13": "key_b.tsv",
    "1867-05-18": "key_b.tsv",
    "1871-01-28": "key_c.tsv",
    "1871-02-09": "key_c.tsv",
}
SWITCH = {}   # id: {number of the word from which another key is used: key file}
LEFT_OUT = []   # decoded, not read: under 60% of the words, not in the total


def load_key(fn):
    return dict(l.split("\t")[:2] for l in (H / fn).read_text(encoding="utf-8").splitlines()[1:] if l)


KEYS = {fn: load_key(fn) for fn in ["key_b.tsv", "key_c.tsv"]}


def lines(fn):
    return [l.strip() for l in (H / fn).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def key_of(d, i):
    fn = DOCS[d]
    for start, other in SWITCH.get(d, {}).items():
        if i >= start:
            fn = other
    return KEYS[fn]


def values(d, i, t):
    """The values of a sign (a sign with two values has them divided by "/"); a letter in clear stands for itself."""
    k = key_of(d, i)
    if t in k:
        return k[t].split("/")
    if t.isalpha() and any(x.isdigit() for x in k):
        return [t]
    return []


def cipher_words(d):
    return [l.split() for l in lines(f"transcription_{d}.txt")]


def reading_words(d):
    body = re.sub(r"\{[^}]*\}", " ", " ".join(lines(f"reading_{d}.md")))
    body = re.sub(r"\([^)]*\)", "", body)
    return [w for w in body.split() if re.search(r"[^\W\d_]|\[", w)]


def fold(s):
    s = s.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("j", "i")
    return re.sub(r"[^a-zß]", "", s)


def output(d, i, w, r=None):
    """Key output of a word. Where a sign has more than one value, the one that the reading takes, else the first."""
    vals = [values(d, i, t) or ["?"] for t in w]
    if r and "[" not in r and any(len(v) > 1 for v in vals):
        for c in itertools.product(*vals):
            if fold("".join(c)) == fold(r):
                return list(c)
    return [v[0] for v in vals]


def pairs(d):
    cw, rw = cipher_words(d), reading_words(d)
    if len(cw) != len(rw):
        sys.exit(f"{d}: {len(cw)} cipher words, {len(rw)} reading words")
    return [(w, r, output(d, i, w, r)) for i, (w, r) in enumerate(zip(cw, rw))]


def build():
    files = {}
    val = "# model: de-modern\n# source: transcription_<id>.txt and the key files, one cipher sign per line (decode_b.py)\n"
    for d in DOCS:
        p = pairs(d)
        files[f"decryption_{d}.txt"] = ("# Output of the key, not corrected. ? = lost or damaged sign.\n\n"
                                        + " ".join("".join(o) for _, _, o in p) + "\n")
        val += f"# {d}\n" + "".join(f"{t}\t{v}\n" for w, _, o in p for t, v in zip(w, o))
    files["validation_b.tsv"] = val
    return files


def count(d):
    ok = 0
    for w, r, o in pairs(d):
        if "[" in r:
            continue
        if fold("".join(o)) != fold(r) or "?" in o:
            sys.exit(f"{d}: unmarked difference {''.join(o)} / {r}")
        ok += 1
    return ok, len(cipher_words(d)), sum(map(len, cipher_words(d)))


def main():
    check = "--check" in sys.argv
    for fn, content in build().items():
        if not check:
            (H / fn).write_text(content, encoding="utf-8", newline="\n")
        elif (H / fn).read_text(encoding="utf-8") != content:
            sys.exit(f"MISMATCH: {fn}")
    O = W = N = 0
    for d in DOCS:
        ok, n, signs = count(d)
        out = d in LEFT_OUT
        print(f"  {d}: {ok} of {n} words, {signs} cipher signs" + (" (decoded, not read; not in the total)" if out else ""))
        if not out:
            O += ok; W += n; N += signs
    print(f"TOTAL: {O} of {W} cipher words ({100 * O / W:.1f}%), {N} cipher signs")
    if check:
        print("OK: decryptions, validation_b.tsv and readings agree with the key.")


if __name__ == "__main__":
    main()
