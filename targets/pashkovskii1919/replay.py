"""Replay the two transcriptions and count only the word decisions marked S."""
import csv
import json
from pathlib import Path
import re
import sys
from collections import Counter

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = dict(key="key.tsv", transcription="transcription.txt", reading="reading.md")


def text(name):
    return (HERE / name).read_text(encoding="utf-8")


def table(name):
    return list(csv.DictReader(text(name).splitlines(), delimiter="\t"))


def keys():
    rows = table("key.tsv")
    frozen = json.loads(text("recto.json"))
    strict = frozen["strict_recto_key"]
    ext = frozen["structural_extension_only_unseen_on_recto"]
    assert len(rows) == len({r["pair"] for r in rows}) == 45
    by_stage = {s: {r["pair"]: r["letter"] for r in rows if r["stage"] == s}
                for s in ("recto", "predicted", "later")}
    assert by_stage["recto"] == strict and by_stage["predicted"] == ext
    assert len(strict) == 32 and len(by_stage["later"]) == 9
    return strict, strict | ext, strict | ext | by_stage["later"]


def lines():
    for line in text("transcription.txt").splitlines():
        if line.startswith(("R", "V")):
            label, *tokens = line.split()
            yield label, tokens


def positions():
    other = {}
    for line in text("second.txt").splitlines():
        if line.startswith(("R", "V")):
            tag, body = line.split(maxsplit=1)
            other[f"{tag[0]}{int(tag[1:]):02}"] = re.findall(r"\b\d\d\b", body)
    for label, tokens in lines():
        active = [t for t in tokens if t.isdecimal()]
        for n, (a, b) in enumerate(zip(active, other.pop(label), strict=True), 1):
            yield f"{label}.{n}", a, b
    assert not other


def files(build=False):
    strict, _, full = keys()
    raw = ["line\ttranscription\trecto key\tall proposals"]
    validation = ["# source: transcription.txt and key.tsv, all active pairs in order.",
                  "# note: Break at clear text, rules, the page turn and open pair 21."]
    for label, tokens in lines():
        def render(k):
            return "".join(k.get(t, "·") if t.isdecimal() else " " + t + " " for t in tokens).strip()
        raw.append("\t".join((label, " ".join(tokens), render(strict), render(full))))
        if label == "V01":
            validation.append("turn\t?")
        for t in tokens:
            if t.isdecimal():
                validation.append(t + "\t" + full.get(t, "?"))
            elif t not in ("/", "-", "[X:19]"):
                validation.append("break\t?")
    for name, rows in [("decryption.tsv", raw), ("validation.tsv", validation)]:
        body = "\n".join(rows) + "\n"
        if build:
            (HERE / name).write_text(body, encoding="utf-8")
        assert text(name) == body, name


# The shared replay folds ASCII. Use distinct Cyrillic escapes as in trud1920.
LATIN = dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюя",
                 "a b w g d e qa z i qi k l m n o p r s t u f h c qc qs qt qb qe qr qd qu qk".split(),
                 strict=True))


def encode(s):
    return "".join(LATIN.get(c, c) for c in s.lower())


def segments():
    strict, ext, full = keys()
    stream = list(positions())
    chunks = re.findall(r"⟦(.*?)⟧", text("reading.md"))
    words = " ".join(chunks).split()
    offset = 0
    for row, word in zip(table("words.tsv"), words, strict=True):
        pairs = row["locked"].split()
        span = stream[offset:offset + len(pairs)]
        offset += len(pairs)
        assert [x[1] for x in span] == pairs and span[0][0] == row["start"] and span[-1][0] == row["end"]
        for name, key, col in (("strict", strict, 1), ("expanded", ext, 1),
                               ("later", full, 1), ("second_strict", strict, 2)):
            assert row[name] == "".join(key.get(x[col], "?") for x in span), row
        w = word.strip(".,!—")
        if row["judgment"] == "S":
            assert row["strict"] == w.lower() and "?" not in w, row
        else:
            assert row["judgment"] == "H" and w.startswith("[") and w.endswith("]"), row
        yield row["start"], [(p, encode(full[p]) if p in full else None) for p in pairs], w, row["judgment"]
    assert offset == len(stream) == 237


def mechanical():
    for label, pairs, _, _ in segments():
        yield label, [pairs]


def reading():
    return {label: encode(word) for label, _, word, _ in segments()}


def measure():
    decisions = Counter((label[0], grade) for label, _, _, grade in segments())
    total = sum(decisions.values())
    holes = decisions["R", "H"] + decisions["V", "H"]
    print(decisions, total - holes, "/", total)
    return dict(cipher_words=total, holes=holes, read_share=round(1 - holes / total, 6))


if __name__ == "__main__":
    files("--build" in sys.argv)
    counts = measure()
    if "--build" not in sys.argv:
        out = json.loads(text("profile.json"))["outcome"]
        assert all(out["texts"][0][k] == v for k, v in counts.items())
        assert out["fraction_read"] == counts["read_share"]
