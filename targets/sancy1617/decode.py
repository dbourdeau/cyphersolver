"""Apply the two key files to the sign lists, and count the words of the readings.

    python decode.py            writes decryption_*.txt and counts.tsv
    python decode.py --check    compares them with the files in the folder

In decryption_*.txt: * cancels a sign beside it, = doubles the letter beside it, <..> a sign for a word, {..} a sign
without a value, (..) clear text; nulls are left out. Word count: the cipher passages are split at spaces and
apostrophes; a word is a hole when any part of it stands in [ ]; [x ?] is the word x with a doubt.
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DOCS = {"king": "key_king_villeroy.tsv", "villeroy": "key_king_villeroy.tsv", "puisieux": "key_puisieux.tsv"}


def key(name):
    k = {}
    for l in (H / name).read_text(encoding="utf-8").splitlines():
        if l and not l.startswith(("# ", "sign\t")):
            s, v = l.split("\t")[:2]
            k[s] = v
    return k


def lines(doc):
    for l in (H / f"transcription_{doc}.txt").read_text(encoding="utf-8").splitlines():
        if "\t" in l and not l.startswith("# "):
            ref, s = l.split("\t", 1)
            yield ref, re.findall(r"\([^)]*\)?|\[[^\]]*\]|\S+", s)


def is_sign(t):
    return t[0] not in "([" and t != "?"


def value(k, t):
    """None when the sign has no value."""
    t = t[:-1] if t.endswith("?") and len(t) > 1 and t not in k else t
    v = k.get(t)
    return None if v in (None, "?") else v


def show(k, t):
    if t[0] == "(":
        return "(..)"
    if t[0] == "[" or t == "?":
        return t
    v = value(k, t)
    if v is None:
        return "{" + t + "}"
    return {"null": "", "cancels": "*", "doubles": "="}.get(v, v if len(v) == 1 else f"<{v}>")


def decryption(doc):
    k = key(DOCS[doc])
    o = [f"# transcription_{doc}.txt with {DOCS[doc]}, made by decode.py"]
    for ref, toks in lines(doc):
        o.append(ref + "\t" + " ".join(x for x in (show(k, t) for t in toks) if x))
    return "\n".join(o) + "\n"


def passages(doc):
    """The cipher passages of the reading, in order."""
    t = (H / f"reading_{doc}.txt").read_text(encoding="utf-8").split("\n", 1)[1]
    t = re.sub(r"(?m)^\*\*.*\*\*$", "", t)
    if doc != "puisieux":
        return [re.sub(r"(?m)^> ?", "", m.group(0)).replace("\n", " ") for m in re.finditer(r"(?:^>.*\n?)+", t, re.M)]
    out, d, cur = [], 0, ""
    for ch in t:
        if ch == "(":
            d += 1
            if d == 1:
                out.append(cur)
                cur = ""
        elif ch == ")":
            d -= 1
        elif not d:
            cur += " " if ch == "\n" else ch
    out.append(cur)
    return [x.strip() for x in out if re.search(r"\w|\.\.", x)]


def words(text):
    """-> [(word, hole)]"""
    text = text.replace("frere ou predecesseur", "frere").replace("66 : avanie", "avanie")
    out, inside = [], False
    for w in re.split(r"[\s'’]+", text):
        hole = inside or "[" in w
        for ch in w:
            inside = ch == "[" or (inside and ch != "]")
        if re.search(r"\w|\.\.", w):
            out.append((w.strip(".,;:!?"), hole or "]" in w))
    return out


def counts():
    o = ["# signs: all signs, nulls, cancel and doubling signs included; words split at spaces and apostrophes", "letter\tsigns\tcipher_words\tholes\tread\tshare"]
    for d in DOCS:
        n = sum(is_sign(t) for _, ts in lines(d) for t in ts)
        w = [x for p in passages(d) for x in words(p)]
        h = sum(x[1] for x in w)
        o.append(f"{d}\t{n}\t{len(w)}\t{h}\t{len(w) - h}\t{1 - h / len(w):.4f}")
    return "\n".join(o) + "\n"


def main():
    out = {f"decryption_{d}.txt": decryption(d) for d in DOCS}
    out["counts.tsv"] = counts()
    bad = 0
    for n, s in out.items():
        p = H / n
        if "--check" in sys.argv:
            same = p.exists() and p.read_text(encoding="utf-8") == s
            bad += not same
            print(n, "ok" if same else "DIFFERS")
        else:
            p.write_text(s, encoding="utf-8", newline="\n")
    print(out["counts.tsv"])
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
