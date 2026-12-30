"""Marquês de Lavradio to the Visconde de Santarém, 21 February and 27 May 1829, vol. II pp. 201-202 and 410-411.
Looks up every printed sign of transcription.txt in key.tsv (a copy of ../lavradio1830santarem/key.tsv, unchanged) and
checks the other files of this folder against the result. Reads files only, writes nothing.
Run: python replay.py   (exit 1 on any difference). Not an adapter for docs/_replay.py."""
import collections
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIGN = re.compile(r"\d+s?|á|\bs\b")

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def table(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter="\t"))

def key():
    return {r["cipher"]: r["plain"] for r in table("key.tsv")}

def bare(text):
    return re.sub(r"<<.*?>>|\[blank\]", " ", text)

def printed():
    """{document: [sign, ...]} from the transcription."""
    out = collections.OrderedDict()
    for line in read("transcription.txt").splitlines():
        if line and not line.startswith("#"):
            label, text = line.split(" ", 1)
            out.setdefault(label.split(".")[0], []).extend(SIGN.findall(bare(text)))
    return out

def copy(name):
    """Signs of one of the two copies, clear words and doubt notes left out."""
    lines = [l.split("|", 1)[1] for l in read(name).splitlines() if re.match(r"\d+\.\d+ \|", l)]
    return SIGN.findall(bare(" ".join(lines)))

def reading():
    # a mark such as [?word] or [...] holds no space, so every item of a span is one word
    return {part.split(":")[0]: " ".join(" ".join(re.findall(r"⟦([^⟧]+)⟧", part)).split())
            for part in read("reading.md").split("\n## ")[1:]}

def main():
    bad = []

    def check(ok, what):
        print(("ok    " if ok else "WRONG ") + what)
        if not ok:
            bad.append(what)

    values, signs, words, spans = key(), printed(), table("words.tsv"), reading()
    decoded = [l.split("\t") for l in read("decryption.txt").splitlines() if l and not l.startswith("#")]
    every = [s for part in signs.values() for s in part]
    check(copy("verification/copie-A/copie.txt") == copy("verification/copie-B/copie.txt") == every,
          f"the two copies and the transcription agree sign by sign ({len(every)} signs)")
    check([[w["group"], w["cipher"], w["key_output"]] for w in words] == decoded, "decryption and word table agree")
    check(all("".join(values.get(s, "#") for s in SIGN.findall(w["cipher"])) == w["key_output"] for w in words),
          "key output of every word comes from key.tsv")
    check(all(w["key_output"] == w["reading"] for w in words if w["class"] == "sure"), "every sure word is the key output unchanged")
    check(all("[" in w["reading"] for w in words if w["class"] != "sure"), "every other word is marked in the reading")
    for doc, part in signs.items():
        mine = [w for w in words if w["group"].startswith(doc + ".")]
        count = collections.Counter(w["class"] for w in mine)
        check([s for w in mine for s in SIGN.findall(w["cipher"])] == part, f"{doc}: the words use all {len(part)} signs in order")
        check([w["reading"] for w in mine] == spans[doc].split(), f"{doc}: the cipher words of reading.md are those of the table")
        print(f"      {doc}: {len(mine)} words, " + ", ".join(f"{count[c]} {c}" for c in ("sure", "probable", "restored", "hole")))
    pairs = re.findall(r"(\d+) ([a-z])\b", "7 a, 4 g, 8 r, 7 a, 10 d, 7 a vel")
    check(all(values[n] == c for n, c in pairs), "vol. II p. 286, number and letter printed together: " + ", ".join(f"{n} {c}" for n, c in dict(pairs).items()) + " as in key.tsv")
    outside = [s for s in every if s not in values]
    print(f"      signs outside the key: {len(outside)} ({', '.join(outside)})")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
