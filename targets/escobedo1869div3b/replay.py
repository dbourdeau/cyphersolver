"""Adapter for docs/_replay.py: escobedo1869div3b (catalogue 13034, further letters). One label per letter."""
import collections
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _lines(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return fh.read().splitlines()


def _key():
    rows = [ln.split("\t") for ln in _lines("key.tsv") if ln and not ln.startswith(("#", "cipher"))]
    return {r[0].strip(): r[1].strip() for r in rows}


def passages():
    """(letter, passage label, [numbers]) for every line of transcription.txt; "#" = no number agreed."""
    for ln in _lines("transcription.txt"):
        if ln.strip() and not ln.startswith("#"):
            label, rest = ln.split(":", 1)
            yield label.split(".")[0], label, rest.split()


def mechanical():
    key, letters = _key(), collections.OrderedDict()
    for letter, _, toks in passages():
        letters.setdefault(letter, []).extend((t, key.get(t)) for t in toks)
    return [(letter, [pairs]) for letter, pairs in letters.items()]


def reading():
    """The cipher passages (inside the double brackets) of each letter of reading.md."""
    out, letter = {}, None
    for ln in _lines("reading.md"):
        m = re.match(r"^## (\w+)\. ", ln)
        if m:
            letter = m.group(1)
        elif letter:
            seg = re.findall(r"⟦(.*?)⟧", ln)
            if seg:
                out[letter] = (out.get(letter, "") + " " + " ".join(seg)).strip()
    return out


def decryption():
    """The body of decryption.txt, rebuilt: key output, "#" for no number, {nn} for a number with no value."""
    key = _key()
    return [f"{label}: " + "".join("#" if t == "#" else key.get(t, "{" + t + "}") for t in toks)
            for _, label, toks in passages()]


if __name__ == "__main__":
    want = decryption()
    have = [ln for ln in _lines("decryption.txt") if ln.strip() and not ln.startswith("#")]
    words = [ln.split("\t") for ln in _lines("words.tsv")[1:]]
    text = reading()
    print("decryption.txt is the key output:", want == have, f"({len(want)} passages)")
    total = collections.Counter()
    for letter, w in text.items():
        rows = [r for r in words if r[0] == letter]
        same = w.split() == [r[5] for r in rows]
        sure = sum(r[11] == "sure" for r in rows)
        marked = sum(bool(re.search(r"[\[{]", x)) for x in w.split())
        print(f"letter {letter}: {sure} of {len(rows)} words sure; reading.md = words.tsv: {same}; "
              f"marked words = holes: {marked == len(rows) - sure}")
        total["all", "sure"] += sure
        total["all", "n"] += len(rows)
        if letter != "9b":
            total["once", "sure"] += sure
            total["once", "n"] += len(rows)
    print("8 June once: {} of {}; both copies: {} of {}".format(
        total["once", "sure"], total["once", "n"], total["all", "sure"], total["all", "n"]))
