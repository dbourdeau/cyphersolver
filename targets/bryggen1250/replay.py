"""Replay the period key. Run without options to verify the committed files."""
import csv
from collections import Counter
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def table(name):
    with (HERE / name).open(encoding="utf-8") as file:
        yield from csv.DictReader((s for s in file if not s.startswith("#")), delimiter="\t")


def groups():
    return {r["group"]: r["signs"].split() for r in table("transcription.tsv")}


def coords(s):
    u, v = s.split("/")
    return int(u), int(v)


KEY = {coords(r["pair"]): r["rune"] for r in table("key.tsv")}
CODE = {v: k for k, v in KEY.items()}
# A compound picture remains one unit. Detached marks without a recoverable
# sign boundary stay visible in the alignment but do not inflate the count.
FAMILIES = {"fish", "star?", "face", "nested?", "wedges", "col", "top", "branch", "loop"}


def counted(token):
    return token.partition(":")[0] in FAMILIES


def pair(sign):
    family, value = sign.split(":")
    if family == "wedges":
        return value.count("^"), value.count("v")
    if family == "loop":
        base, lower = value.split("+")
        row, upper = coords(base)
        return row, upper + int(lower)
    if family == "fish":
        value = value.split("+")[0]  # secondary punctures, not lateral fins
    return coords(value)


def axis(s):
    if s in ("?", "1+?"):
        return (1, 2, 3)
    return tuple(map(int, s.rstrip("?").split("~")))


def choices(sign):
    """Sets conditional on the visible position counts in the damaged groups."""
    family, _, marks = sign.partition(":")
    if family in ("col", "top", "branch"):
        a, b = marks.split("/")
        return [KEY[p] for p in product(axis(a), axis(b)) if p in KEY]
    return [KEY[pair(sign)]]


def decode(sign):
    family, _, marks = sign.partition(":")
    if not counted(sign):
        return sign
    if family == "star?":
        return "[" + sign + "]"
    if family == "face":
        external, internal = marks.split(",")
        x = "{i|a}?" if external == "2/3+?" else KEY[coords(external)]
        return "(" + x + "," + KEY[coords(internal)] + ")?"
    if family == "nested?":
        top, outer, inner, lower = marks.split(",")
        alt = "|".join(KEY[coords(p)] for p in inner.split("~"))
        return f"({KEY[coords(top)]},{KEY[coords(outer)]},{{{alt}}},[{lower}])?"
    values = choices(sign)
    raw = values[0] if len(values) == 1 else "{" + "|".join(values) + "}"
    return raw + ("?" if "?" in marks else "")


def encode(word, family):
    result = []
    for c in word:
        a, b = CODE[c]
        if family == "wedges":
            marks = "v" * b + "^" * a
        elif family == "loop":
            marks = f"{a}/{(b+1)//2}+{b//2}"
        else:
            marks = f"{a}/{b}"
        result.append(f"{family}:{marks}")
    return result


def controls():
    assert len(KEY) == len(CODE) == 16
    assert "".join(KEY[p] for p in sorted(KEY, key=lambda p: (-p[0], p[1]))) == "fuþorkhniastbmly"
    # Same lengths and graphic channels, no restoration. Also test every cell.
    for family, plain in [("fish", "arni"), ("loop", "sinu"), ("wedges", "k"),
                          ("col", "olafr"), ("top", "runar"), ("branch", "alfr")]:
        cipher = encode(plain, family)
        assert "".join(map(decode, cipher)) == plain
        print("control", family, " ".join(cipher), "=>", plain)
    assert "".join(map(decode, encode(CODE, "fish"))) == "".join(CODE)
    # Independent of the inverse encoder. B266 begins in ordinary runes.
    for raw, expected in [("3/3 3/4 3/5 3/3 3/5", "þorþr"),
                          ("3/6 3/2 3/3 3/6 2/3 3/1 2/3", "kuþkifi"),
                          ("2/5 2/3 2/2 3/2", "sinu")]:
        assert "".join(KEY[coords(p)] for p in raw.split()) == expected
    # Deliberately change one right fin and then swap axes.
    assert decode("fish:2/3") != decode("fish:2/2")
    assert (4, 2) not in KEY and (6, 3) not in KEY


def derived(write=False):
    controls()
    cipher = ["# N B287. Graphic units in the eight possible binary passages only."]
    lines = ["# Mechanical output. Conditional alternatives in braces, compound components",
             "# in parentheses in catalogue order. Other marks copied. See NOTES.md.",
             "group\tposition\tsign\toutput\tcounted"]
    trans = groups()
    scoped = {}
    assert list(trans) == ["a1", "a2", "a3"] + [f"b{i}" for i in range(1, 11)]
    for label, signs in trans.items():
        subset = [s for s in signs if counted(s)]
        if subset:
            scoped[label] = subset
            cipher.extend(["# " + label, " ".join(subset)])
        for i, s in enumerate(signs, 1):
            lines.append(f"{label}\t{i}\t{s}\t{decode(s)}\t{int(counted(s))}")
    for path, body in [("cipher.txt", cipher), ("decryption.tsv", lines)]:
        expected = "\n".join(body) + "\n"
        if write:
            (HERE / path).write_text(expected, encoding="utf-8")
        elif (HERE / path).read_text(encoding="utf-8") != expected:
            raise ValueError(f"{path} differs from replay")
    score = list(table("reading.tsv"))
    assert [r["group"] for r in score] == list(scoped)
    total = secure = 0
    for r in score:
        signs = scoped[r["group"]]
        answers = r["reading"].split()
        assert len(signs) == len(answers)
        for token, reading in zip(signs, answers):
            if reading.startswith("[?"):
                assert reading == "[?" + token + "]"
            else:
                assert reading == decode(token) and reading in CODE
                secure += 1
            total += 1
    core = [pair(s) for g in ("a1", "b2", "b9") for s in trans[g]]
    print("a1 + b2 + b9", len(core), "pairs", Counter(core))
    print("Graphic tokens", Counter(s for signs in scoped.values() for s in signs))
    print(f"Secure sense {secure}/{total} ({secure/total:.1%})")
    assert total == 27 and secure == 0


if __name__ == "__main__":
    derived("--write" in sys.argv[1:])
