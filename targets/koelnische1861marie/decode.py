"""Apply the key to the transcriptions, count what is read, and check the files against each other.

    python decode.py            writes decryption_<id>.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading_<id>.md, prints the counts

transcription_<id>.txt: the notice as printed stands in the comment lines; below them one cipher word per line,
one sign per token ("_" is a lost sign). In reading_<id>.md the words in { } are clear text, ( ) fills out what the
writer cut short and [ ] marks what the key does not give for the signs as printed."""
import itertools
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DOCS = {   # id: key file
    "1861-05-24": "key.tsv",
    "1861-06-08": "key.tsv",
    "1861-06-20": "key.tsv",
    "1861-06-30": "key.tsv",
    "1861-07-01": "key.tsv",
    "1861-07-06": "key.tsv",
    "1861-07-07": "key.tsv",
    "1861-07-14": "key.tsv",
    "1861-07-20": "key.tsv",
    "1861-07-22": "key.tsv",
    "1861-07-24": "key.tsv",
    "1861-08-04": "key.tsv",
    "1861-08-10": "key.tsv",
    "1861-08-22": "key.tsv",
    "1861-08-27": "key.tsv",
    "1861-09-11": "key.tsv",
    "1861-09-13": "key.tsv",
    "1861-10-03": "key.tsv",
    "1861-10-07": "key.tsv",
    "1861-10-09": "key.tsv",
    "1861-10-12": "key.tsv",
    "1861-11-08": "key_b.tsv",
    "1861-11-23": "key_b.tsv",
    "1861-12-04": "key_b.tsv",
    "1861-12-21": "key_b.tsv",
    "1861-12-24": "key_b.tsv",
    "1862-01-05": "key_b.tsv",
    "1862-01-06": "key_b.tsv",
    "1862-01-31": "key_b.tsv",
    "1862-02-10": "key_b.tsv",
    "1862-02-11": "key_b.tsv",
    "1862-02-18": "key_b.tsv",
    "1862-02-21a": "key_b.tsv",
    "1862-02-21b": "key_b.tsv",
    "1862-02-24": "key_b.tsv",
    "1862-02-25": "key_b.tsv",
    "1862-02-27": "key_b.tsv",
    "1862-03-10": "key_b.tsv",
    "1862-03-27": "key_b.tsv",
    "1862-04-15": "key_b.tsv",
    "1862-04-17": "key_b.tsv",
    "1862-05-01": "key_b.tsv",
}
SWITCH = {}   # id: {number of the word from which another key is used: key file}
LEFT_OUT = []   # decoded, not read: under 60% of the words, not in the total


def load_key(fn):
    return dict(l.split("\t")[:2] for l in (H / fn).read_text(encoding="utf-8").splitlines()[1:] if l)


KEYS = {fn: load_key(fn) for fn in ["key.tsv", "key_b.tsv"]}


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
    val = "# model: de-modern\n# source: transcription_<id>.txt and the key files, one cipher sign per line (decode.py)\n"
    for d in DOCS:
        p = pairs(d)
        files[f"decryption_{d}.txt"] = ("# Output of the key, not corrected. ? = lost or damaged sign.\n\n"
                                        + " ".join("".join(o) for _, _, o in p) + "\n")
        val += f"# {d}\n" + "".join(f"{t}\t{v}\n" for w, _, o in p for t, v in zip(w, o))
    files["validation.tsv"] = val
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
        print("OK: decryptions, validation.tsv and readings agree with the key.")


if __name__ == "__main__":
    main()
