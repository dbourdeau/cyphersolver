"""Checks ALIGNMENT.txt against ../transcription.txt (same numbers, same order), prints each line as spelled,
and writes ../key_hand.tsv (one row per number and value). Descriptive counts only: no score, no control, no held-out line.
Run: python3 -I -B check.py"""
import collections, pathlib, re

here = pathlib.Path(__file__).resolve().parent


def is_number(t):
    return re.search(r"\d", t) and not re.search(r"[A-Za-z«]", t)


def lines(path):
    for row in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(L\d+) : (.*)", row)
        if m:
            yield m.group(1), m.group(2)


def digits(token):
    """Possible numbers named by a token; one for a plain number."""
    out = set()
    for a in re.sub(r"[\[\]~]", "", token).split("/"):
        m = re.match(r"(.*)\{(.*)\}(.*)", a)
        out |= {m[1] + x + m[3] for x in m[2].split("|")} if m else set(a.split("|"))
    return out


source = {n: [t for t in body.split(":") if is_number(t)] for n, body in lines(here.parent / "transcription.txt")}
values = collections.defaultdict(collections.Counter)
places = placed = doubtful = 0
for name, body in lines(here / "ALIGNMENT.txt"):
    pairs = [p.rsplit("=", 1) for p in body.split()]
    # a doubtful pair of numbers is one token in the transcription
    src = []
    for t in source.pop(name):
        m = re.fullmatch(r"\[(\d+)\|(\d+)/(\d+)\|(\d+)\]", t)
        src += [f"[{m[1]}|{m[3]}]", f"[{m[2]}|{m[4]}]"] if m else [t]
    assert len(src) == len(pairs), (name, len(src), len(pairs))
    for t, (n, seg) in zip(src, pairs):
        assert digits(n) <= digits(t) or digits(t) & digits(n), (name, t, n)
        places += 1
        placed += seg != "?"
        if n.startswith("["):
            doubtful += 1
        else:
            values[n.strip("~")][seg] += 1
    print(name, " ".join(seg for _, seg in pairs))
assert not source, source

multi = {n: c for n, c in values.items() if sum(c.values()) > 1}
one = [n for n, c in multi.items() if len(c) == 1 and "?" not in c]
print(f"places {places}, given a segment {placed}, doubtful numbers left out of the table {doubtful}")
print(f"numbers seen twice or more {len(multi)}, one value at every place {len(one)}")
print("not so:", {n: dict(c) for n, c in multi.items() if n not in one})
with open(here.parent / "key_hand.tsv", "w", encoding="utf-8") as f:
    f.write("# Hand alignment, post hoc, NOT VALIDATED: values proposed from hand_alignment/ALIGNMENT.txt, no held-out test.\n")
    f.write("# Written by hand_alignment/check.py. '?' = not placed there. Numbers doubtful in the transcription are left out.\n")
    f.write("number\tsegment\tplaces\n")
    for n in sorted(values, key=int):
        for seg, k in values[n].most_common():
            f.write(f"{n}\t{seg}\t{k}\n")
