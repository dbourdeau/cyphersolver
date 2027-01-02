"""Reconstruct both SIRIUS texts from the figures. Standard library, no fitting."""
from collections import Counter
from pathlib import Path
from fractions import Fraction
import csv
import hashlib
import json
import math
import re

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv and orders.json", transcription="7098/cipher.txt and S25/cipher.txt",
               reading="7098/ru.txt and S25/ru.txt")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter="\t"))


def body(name):
    return re.sub("⟨[^⟩]*⟩", "", read(name)).split()


ORDERS = json.loads(read("orders.json"))
KEY = {r["sign"]: r["literal"] for r in rows("key.tsv") if r["literal"] != "_"}
# Physical positions of the framing words, not additional letters of the prose.
SERVICE = {"7098": {0: ".", 1: "прод", 5: ".", 211: "абза?", 307: "абзац", 376: "абзац"},
           "S25": {133: "_"}}


def groups(doc):
    g = body(doc + "/cipher.txt")
    assert all(re.fullmatch(r"[0-9?]{5}", s) for s in g)
    if doc == "7098":
        assert len(g) == 178 and g[5] + g[11] == "".join(x[0] for x in g[:5] + g[6:11])
    else:
        assert len(g) == 98 and "".join(g[:2]) == "3021582750"
        assert "".join(x[-1] for x in g[2:12]) == "3091582750"
        assert len(read("S25/cipher.txt").split("⟨Two or three")[0].split("⟩")[-1].split()) == 54
    return g


def route(doc, g, order, gap=38):
    """Remove the checks, expand the losses, then fill each column downwards."""
    digits = []
    for i, field in enumerate(g, 1):
        if doc == "7098":
            if i in (6, 12):
                continue
            take = range(2 if i <= 12 else 1, 6)
        else:
            if i <= 2:
                continue
            take = range(1, 5 if i <= 12 else 6)
        digits.extend((field[j-1], f"{i}.{j}") for j in take)
        if (doc, i) == ("7098", 81):
            digits.extend([("?", "lost")] * 55)
        if (doc, i) == ("S25", 54):
            digits.extend([("?", "lost")] * (2 * gap))
    if doc == "7098":
        assert digits.pop() == ("0", "178.5")
    else:
        digits.extend([("?", "end?")] * 4)
    n, w = len(digits) // 2, len(order)
    assert len(digits) == 2*n and sorted(order) == list(range(w))
    seq = [p for col in order for p in range(col, n, w)]
    result = [None] * n
    for ct, pt in enumerate(seq):
        (a, u), (b, v) = digits[2*ct:2*ct+2]
        sign = a + b
        value = KEY.get(sign, "?" if "?" in sign else "_")
        result[pt] = (pt, pt//w, pt%w, order.index(pt%w), ct, u, v, sign, value)
    assert "".join(result[p][7] for p in seq) == "".join(d for d, _ in digits)
    return result


def cells(doc):
    return route(doc, groups(doc), ORDERS[doc])


def norm(s):
    return re.sub("[^а-я]", "", s.lower()).translate(str.maketrans({"й":"и", "э":"е", "ъ":""}))


def edition(doc):
    """Align every divided Russian word with the precise span it replaces."""
    data = cells(doc)
    assert [list(map(str, r)) for r in data] == [list(r.values()) for r in rows(doc + "/pairs.tsv")]
    words = [w for w in body(doc + "/ru.txt") if w != "—"]
    i = j = 0
    spans = []
    for literal in read(doc + "/literal.txt").split():
        end = i + len(literal)
        span = data[i:end]
        assert literal == "".join(x[8] for x in span)
        if i in SERVICE[doc]:
            assert literal == SERVICE[doc][i]
        else:
            word = words[j].lower().replace("ё", "е")
            j += 1
            marked = "[" in word
            assert word.count("[") == word.count("]") == int(marked)
            value = norm(word) if "…" not in word else "?"
            if (doc, i) == ("S25", 172):
                assert literal == "норпра_" and span[-1][7] == "67"
                value += "?"  # the second possible stop stays attached to the abbreviation
            assert len(value) == len(literal), (doc, i, word, literal)
            doubtful = any(t[7] in ("35", "55", "74", "94") for t in span)
            assert marked == (doubtful or value != literal or not literal.isalpha()), (doc, i, word)
            spans.append((span, value, marked))
        i = end
    assert i == len(data) and j == len(words)
    assert sum(m for _, _, m in spans) == read(doc + "/en.txt").count("[")
    return spans


def seal_test(a):
    # The cropped border groups 163–165 were excluded before scoring.
    g = groups("7098")
    assert hashlib.sha256(" ".join(g[162:]).encode()).hexdigest() == (
        "e2e19d9d0e7d335f57ae21fbd6438a3e373a92119abdd7406b26afb3273c45a1")
    hidden = route("7098", g[:162] + ["?????"]*15 + ["????0"], ORDERS["7098"])
    prior = "".join(t[8] for t in hidden)
    released = read("tests/7098-release.txt").splitlines()
    assert released[-1] == "".join(t[8] for t in a)
    scored = sorted(a, key=lambda r: r[4])[430:]
    preds = rows("tests/7098-predictions.tsv")
    for row, guess, line in zip(scored, preds, released[3:35], strict=True):
        pt, ct = row[0], row[4]
        assert int(guess["ct0"]) == ct and int(guess["pt0"]) == pt
        assert int(row[5].split(".")[0]) >= 166 and prior[pt] == "?"
        assert (guess["before"], guess["after"]) == (prior[max(0, pt-7):pt], prior[pt+1:pt+8])
        assert line.split() == list(map(str, [ct, pt, int(row[7]), guess["guess"], row[8],
                                             int(row[8] == guess["guess"])]))
    target = "".join(t["guess"] for t in preds)
    observed = "".join(t[8] for t in scored)
    assert Counter(t[2] for t in scored) == {13:9, 19:23}
    assert Counter(target[:9]) == Counter(observed[:9])
    assert Counter(target[9:]) - Counter(observed[9:]) == {"х":1}
    assert Counter(observed[9:]) - Counter(target[9:]) == {"е":1}
    # To get the maximum, the spare е must replace one predicted х.
    def multiplicity(s):
        return math.prod(math.factorial(k) for k in Counter(s).values())
    p = Fraction(multiplicity(observed[:9]) * multiplicity(observed[9:]) * target[9:].count("х"),
                 math.factorial(9) * math.factorial(23))
    hits = sum(x == y for x, y in zip(target, observed))
    assert hits == 31 and str(p) in released[35] and hits >= 20 and p < Fraction(1, 1000)
    return hits, p


def blind_test(b):
    old = read("tests/S25-masked.txt").split()
    assert hashlib.sha256(" ".join(old).encode()).hexdigest() == (
        "24b1635f5ea834ad0df5a9d112667628e5bbc3756920786d2bc2a75ff7aebeb9")
    assert old.pop(54) == "*"
    raw = read("tests/S25-blind.txt").split()
    assert raw[33] == "29111[corr:92111]"
    base = [w.split("[")[0] for w in raw]
    g = groups("S25")
    assert base[:33] + ["92111"] + base[34:] == g
    changes = {f"{i}.{j}": (x, y, z) for i, cols in enumerate(zip(old, base, g, strict=True), 1)
               for j, (x, y, z) in enumerate(zip(*cols, strict=True), 1) if x != z}
    assert sum(v[0] == "?" for v in changes.values()) == 38
    assert {k for k, v in changes.items() if v[0] != "?"} == {"16.2", "18.4", "40.3", "78.4"}
    assert changes == {t["group.digit"]: (t["masked_input"], t["line"], t["adopted"])
                       for t in rows("S25/changes.tsv")}
    order = ORDERS["S25"]
    mask = route("S25", old, order)
    proposal = "".join(read("tests/S25-proposal.txt").split())
    assert len(proposal) == len(b) == 275
    assert all(proposal[span[0][0]:span[-1][0]+1] == value for span,value,_ in edition("S25"))
    positions = [i for i in range(len(b)) if "?" in mask[i][7] and b[i][7].isdigit()]
    doubles = [i for i in positions if mask[i][7] == "??"]
    assert len(positions) == 32 and len(doubles) == 5
    assert all(b[i][8] == proposal[i] for i in doubles)
    assert [i for i, t in enumerate(b) if t[8].isalpha() and t[8] != proposal[i]] == [17,33,49,52,57,76]
    def compare(data):
        return (sum(data[i][8] == proposal[i] for i in positions),
                sum(data[i][8].isalpha() for i in positions))
    assert compare(route("S25", base, order)) == (26,28) and compare(b) == (28,29)
    twin = order.copy()
    twin[9], twin[10] = twin[10], twin[9]
    assert [r[7] for r in route("S25", g, twin)] == [r[7] for r in b]
    long1 = route("S25", g, [10,14,6,1,3,4,9,18,15,17,0,8,13,11,5,12,2,16,7], 39)
    long2 = route("S25", g, [12,16,8,3,5,6,11,1,17,0,2,10,15,13,7,14,4,18,9], 40)
    signs = [r[7] for r in b]
    assert [r[7] for r in long1] == ["??"] + signs
    assert [r[7] for r in long2] == ["??", signs[-1], "??"] + signs[:-1]
    assert [r[7] for r in b if r[3] in (9,10)] == ["??"] * 28
    assert [r[8] for r in b if r[3] in (9,10)] == ["?"] * 28
    return compare(b)


def extent():
    """Each prose span, including the wholly open 96. Tests address letters only."""
    result = ["doc\tstart\tend_exclusive\tliteral\treading\thole\ttested_positions\tmatched_positions"]
    for doc in ORDERS:
        if doc == "7098":
            guesses = {int(r["pt0"]):r["guess"] for r in rows("tests/7098-predictions.tsv")}
        else:
            old = read("tests/S25-masked.txt").split()
            old.pop(54)
            prior = route(doc, old, ORDERS[doc])
            proposal = "".join(read("tests/S25-proposal.txt").split())
            guesses = {i:proposal[i] for i,r in enumerate(cells(doc))
                       if r[7].isdigit() and "?" in prior[i][7]}
        words = [w for w in body(doc + "/ru.txt") if w != "—"]
        for (span, _, marked), word in zip(edition(doc), words, strict=True):
            tested = [r[0] for r in span if r[0] in guesses]
            hits = [r[0] for r in span if guesses.get(r[0]) == r[8]]
            result.append("\t".join([doc, str(span[0][0]), str(span[-1][0]+1),
                         "".join(t[8] for t in span), word, str(int(marked)),
                         " ".join(map(str, tested)) or "-", " ".join(map(str, hits)) or "-"]))
    return "\n".join(result) + "\n"


def audit():
    sums = read("SHA256SUMS.txt").splitlines()
    for line in sums:
        digest, name = line.split("  ")
        content = (ROOT / name).read_bytes()
        if not name.endswith(".gz"):
            content = content.replace(b"\r", b"")
        assert hashlib.sha256(content).hexdigest() == digest, name
    assert len(KEY) == 47 and "67" not in KEY and "33" not in KEY
    assert read("extent.tsv") == extent()
    out = json.loads(read("profile.json"))["outcome"]
    total = exact = 0
    val = []
    for doc in ORDERS:
        data = cells(doc)
        counts = Counter(t[7] for t in data if t[7].isdigit())
        assert counts == Counter({r["sign"]:int(r[doc]) for r in rows("key.tsv")})
        if val:
            val.append("boundary\t?")
        val.extend(t[7]+"\t"+t[8].replace("_","?") for t in data)
        spans = edition(doc)
        n = len(spans)
        holes = sum(marked for _, _, marked in spans)
        t = next(t for t in out["texts"] if t["doc"] == doc)
        assert (n, holes, round(1-holes/n,6)) == (
            t["cipher_words"], t["holes"], t["read_share"])
        if t["state"] != "decoded, not read":
            total += n
            exact += n-holes
    assert val == [x for x in read("validation.tsv").splitlines() if not x.startswith("#")]
    assert out["fraction_read"] == round(exact/total, 6)
    hits, tail = seal_test(cells("7098"))
    blind, assigned = blind_test(cells("S25"))
    return f"{exact}/{total} words. 7098 {hits}/32 (tail {tail}). S25 {blind}/32, {blind}/{assigned} assigned."


# docs/_replay compares ASCII only. Represent each Russian letter by a distinct
# fixed-width pair, avoiding its i/j and u/v folds. The Cyrillic audit above
# checks every literal before projecting the whole-word editorial brackets.
def transport(s):
    return "".join("#" if c == "?" else
                   "ab"[(ord(c)-1072)//16] + "abcdefghklmnopqr"[(ord(c)-1072)%16] for c in s)


def mechanical():
    return [(doc, [[(r[7], transport(r[8]) if r[8].isalpha() else None) for r in span]
                   for span, _, _ in edition(doc)]) for doc in ORDERS]


def reading():
    audit()
    return {doc: " ".join("[" + transport(text) + "]" if marked else transport(text)
                          for _, text, marked in edition(doc)) for doc in ORDERS}


if __name__ == "__main__":
    print(audit())
