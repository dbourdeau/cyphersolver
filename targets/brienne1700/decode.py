"""Decipher transcription.txt with key.tsv and compare with reading.md.

    python decode.py            write decryption.txt and print the count
    python decode.py --check    compare only; exit 1 on a difference

A word is a word of the reading inside the marks; a word with [ ] is a hole. l'ennemy, l'action, s'il, j'iray and
quelqu'autre count as one word each. The keyword starts anew at each piece of cipher."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ALPHA = "4abcdefghiklmnopqrstuxyz"
rd = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read().replace("\r", "")
SHIFT = [int(l.split("\t")[2]) for l in rd("key.tsv").split("\n") if re.match(r"\d\t", l)]


def decipher(s):
    out, i = [], 0
    for c in s:
        if c in ALPHA:
            out.append(ALPHA[(ALPHA.index(c) - SHIFT[i % len(SHIFT)]) % 24]); i += 1
    return "".join(out)


def runs():
    t = "\n".join(l for l in rd("transcription.txt").split("\n") if not l.startswith("#"))
    return re.findall("\u27e6([^\u27e7]*)\u27e7", t)


def fold(s):
    s = re.sub(r"[^a-z\u00e9\[\]]", "", s.lower()).replace("\u00e9", "e")
    return s.replace("v", "u").replace("j", "i")


def main():
    lines = ["# Output of the key, not corrected: piece of cipher, cipher letters, plain letters."]
    plain = []
    for n, r in enumerate(runs(), 1):
        c = "".join(x for x in r if x in ALPHA); p = decipher(r); plain.append(p); lines.append(f"{n}\t{c}\t{p}")
    text, bad = "\n".join(lines) + "\n", 0
    if "--check" in sys.argv:
        bad += text != rd("decryption.txt")
    else:
        open(os.path.join(HERE, "decryption.txt"), "w", encoding="utf-8", newline="\n").write(text)
    sp = re.findall("\u27e6([^\u27e7]*)\u27e7", rd("reading.md").split("## French", 1)[1].split("## English", 1)[0])
    assert len(sp) == len(plain), (len(sp), len(plain))
    words = holes = 0
    for p, s in zip(plain, sp):
        ws = s.split(); words += len(ws); holes += sum("[" in w for w in ws)
        f = fold(s); f2 = re.sub(r"\[[a-z]\]", ".", f)
        if not re.fullmatch(f2, p):
            bad += 1; print("differs:", p, f2)
        if "." in f2: print("hole:", p, "|", s)
    print(f"{len(plain)} pieces, {sum(map(len, plain))} cipher letters, {words - holes} of {words} words ({100*(words-holes)/words:.1f}%)")
    print("result:", "differs" if bad else "ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
