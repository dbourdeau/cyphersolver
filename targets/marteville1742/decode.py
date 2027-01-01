"""Apply the key to the transcriptions, count what is read, and check the files against each other.

    python decode.py            writes decryption_<id>.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading_<id>.md, prints the counts

transcription_<id>.txt: the text as printed or written stands in the comment lines; below them one cipher word per
line, one sign per token ("_" is a lost or damaged sign). In key.tsv "(null)" is a sign without a letter and "(open)"
one without a known value. In reading_<id>.md the words in { } are clear text, and [ ] marks what the key does not
give for the signs as they stand."""
import pathlib
import re
import sys
import unicodedata

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1742-09-18", "1744-03-31", "1744-04-04", "1744-04-18", "1744-06-02", "1744-07-25", "1744-07-28", "1744-08-01", "1744-08-18", "1745-03-13", "1745-08-10"]
LETTERS_STAND = False   # a letter that is not in the key stands for itself
FIRST_SIGN_DUMMY = False   # the first sign of every word means nothing
REPEAT_SIGN = ''   # this sign repeats the letter before it
BACKWARDS = {}   # "words": each word backwards; "line": the whole line
MODEL = "nl-modern"


def load_key():
    k = {}
    for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if l.strip():
            c = l.split("\t")
            k[c[0]] = {"(null)": "", "(open)": None}.get(c[1], c[1])
    return k


KEY = load_key()


def lines(fn):
    return [l.strip() for l in (H / fn).read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def cipher_words(d):
    return [l.split() for l in lines(f"transcription_{d}.txt")]


def value(t):
    if t in KEY:
        return KEY[t]
    if LETTERS_STAND and t.isalpha():
        return t.lower()
    return None


def units(d):
    """[[(sign, value), ...] per cipher word, in the order of the plain text]; value None = no value."""
    out = []
    for w in cipher_words(d):
        u = []
        for n, t in enumerate(w):
            if FIRST_SIGN_DUMMY and n == 0:
                u.append((t, ""))
            elif REPEAT_SIGN and t == REPEAT_SIGN:
                u.append((t, u[-1][1]))
            else:
                u.append((t, value(t)))
        out.append(u[::-1] if BACKWARDS.get(d) else u)
    return out[::-1] if BACKWARDS.get(d) == "line" else out


def output(u):
    return "".join("?" if v is None else v for _, v in u)


def reading_words(d):
    body = re.sub(r"\{[^}]*\}", " ", " ".join(lines(f"reading_{d}.md")))
    return [w for w in body.split() if re.search(r"[^\W\d_]|\[", w)]


def fold(s):
    s = unicodedata.normalize("NFD", s.lower()).replace("v", "u").replace("j", "i")
    return "".join(c for c in s if c.isalpha() and not unicodedata.combining(c))


def pairs(d):
    """(units, key output, word or words of the reading); a code that stands for two words takes two."""
    rw, i, out = reading_words(d), 0, []
    for u in units(d):
        o = output(u)
        n = len(o.split()) or 1
        out.append((u, o, " ".join(rw[i:i + n])))
        i += n
    if i != len(rw):
        sys.exit(f"{d}: the key gives {i} words, the reading has {len(rw)}")
    return out


def build():
    files = {}
    val = f"# model: {MODEL}\n# source: transcription_<id>.txt and key.tsv, one cipher sign per line (decode.py)\n"
    for d in DOCS:
        p = pairs(d)
        files[f"decryption_{d}.txt"] = ("# Output of the key, not corrected. ? = a sign that is lost, damaged or without a known value.\n\n"
                                        + " ".join(o or "?" for _, o, _ in p) + "\n")
        val += f"# {d}\n" + "".join(f"{t}\t{v if v else ('' if v == '' else '?')}\n" for u, _, _ in p for t, v in u)
    files["validation.tsv"] = val
    return files


def count(d):
    """(words read, cipher words, signs). A word with any [ ] in the reading is a hole."""
    ok = 0
    for u, o, r in pairs(d):
        if "[" in r:
            continue
        if "?" in o or fold(o) != fold(r):
            sys.exit(f"{d}: unmarked difference {o} / {r}")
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
        print(f"  {d}: {ok} of {n} words, {signs} cipher signs")
        O += ok; W += n; N += signs
    print(f"TOTAL: {O} of {W} cipher words ({100 * O / W:.1f}%), {N} cipher signs")
    if check:
        print("OK: decryptions, validation.tsv and readings agree with the key.")


if __name__ == "__main__":
    main()
