"""Replay the DJIM figures, local predictions and strict word counts. Python 3.10+."""
import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv and orders.json", transcription="1314, Kopp, 74: cipher.txt",
               reading="1314, Kopp, 74: ru.txt (mask bracketed words), extent.tsv")
# Intervals are in the received stream, before inserting hypothesized losses.
RESERVES = {"1314": [(150, 162), (315, 327)], "Kopp": [(73, 84), (273, 284)],
            "74": [(101, 112), (381, 392)]}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter="\t"))


def body(name):
    return re.sub("⟨[^⟩]*⟩", "", read(name))


ORDERS = json.loads(read("orders.json"))
# The historical forecasts, literals and validation encoded separator 39 as х.
# Restore only that token for replay. The display key records its likely function.
KEYS = {d: {r["sign"]: "х" if (r["sign"], r[k]) == ("39", "|") else r[k]
            for r in rows("key.tsv") if r[k] != "_"}
        for d, k in zip(ORDERS, ["initial", "expanded", "expanded"], strict=True)}


def strips(d):
    """Return the digits to pair, with source field and digit addresses."""
    g = body(d + "/cipher.txt").split()

    def digits(fields):
        return [(a, f"{j}.{k}") for j, word in fields for k, a in enumerate(word, 1)]

    if d == "1314":
        assert len(g) == 163 and g[0] == g[-1] == "87399" and g[71] == g[72] == "10143"
        assert [g[j] for j in (100, 109, 110)] == ["1807.", "8440", ".9?41"]
        s = digits((i, "?????" if i in (100, 109, 110) else w)
                   for i, w in enumerate(g) if 0 < i < 162 and i != 72)
        assert "".join(c for c, _ in s[-2:]) == "00"
        return [s[:-2]]
    if d == "74":
        assert len(g) == 206 and g[0] == "?2650" and g[60] == "080750"
        return [digits(enumerate(g[1:60], 2))[:-1], digits(enumerate(g[61:], 62))[:-1]]
    assert d == "Kopp" and len(g) == 149 and g[44] == "3" and g[-2:] == ["18000", "86416"]
    parts = [g[:45], g[45:67], g[67:89], g[89:]]
    a, b, c, e = [digits((f"S{i}.{j}", w) for j, w in enumerate(part, 1))
                  for i, part in enumerate(parts, 1)]
    return [a[:-1], b[1:-1], c, e[:-8]]


def route(d, order=None, gaps=None):
    """Strip checks, pair intact digits and put each column back into place."""
    cols = order or ORDERS[d]["columns"]
    width = len(cols)
    assert sorted(cols) == list(range(width))
    wire = []
    received = 0
    for strip, lost in zip(strips(d), gaps or ORDERS[d]["loss_after_strip"], strict=True):
        for (a, x), (b, y) in zip(strip[::2], strip[1::2], strict=True):
            wire.append((received, a + b, x, y))
            received += 1
        wire.extend([(-1, "--", "-", "-")] * lost)
    height, rem = divmod(len(wire), width)
    assert not rem
    cells = [None] * len(wire)
    for ct, (rx, sign, first, last) in enumerate(wire):
        rank, row = divmod(ct, height)
        col = cols[rank]
        pt = row * width + col
        held = any(a <= rx < b for a, b in RESERVES[d])
        kind = ("test" if held else "loss" if rx < 0 else
                "development" if sign.isdigit() else "masked")
        cells[pt] = (pt, row, col, rank, ct, rx, first, last, sign, kind, KEYS[d].get(sign, "?"))
    return cells


def vote(data, proposal, exclude=()):
    counts = defaultdict(Counter)
    for row, letter in zip(data, proposal, strict=True):
        if row[9] == "development" and row[0] not in exclude and letter != "?":
            counts[row[8]][letter] += 1
    return {s: c for s, v in counts.items() for c, n in v.items() if n >= 2 and n*2 > v.total()}


def edition(d):
    """Reject an unmarked word unless all its letters survive a fresh vote outside it."""
    data = route(d)
    a = json.loads(read(f"tests/{d}.json"))
    old = {} if d == "1314" else KEYS["1314"] if d == "Kopp" else KEYS["Kopp"]
    assert KEYS[d] == a["table"]
    if d != "74":
        assert KEYS[d] == {**vote(data, a["proposal"]), **old}
    else:
        assert KEYS[d] == old
    freq = Counter(t[8] for t in data if t[9] == "development")
    tests = {int(r["pt"]) for r in rows(f"tests/{d}.tsv") if r["match"] == "1"}
    spans = [r for r in rows("extent.tsv") if r["doc"] == d]
    russian = iter(w for w in body(d + "/ru.txt").split() if w != "—")
    start = 0
    out = []
    for span, raw in zip(spans, read(d + "/literal.txt").split(), strict=True):
        end = start + len(raw)
        chunk = data[start:end]
        assert (start, end) == (int(span["start"]), int(span["end_exclusive"]))
        assert raw == span["literal"] == "".join(t[10] for t in chunk)
        word = span["proposal"]
        assert word == a["proposal"][start:end]
        assert span["test_hits"] == (",".join(str(i) for i in range(start, end) if i in tests) or "-")
        role = span["role"]
        if role == "service":
            assert span["reading"] == "-" and span["counted"] == "0"
        else:
            token = next(russian)
            certain = (role == "body" and len(word) >= 3 and raw == word and word.isalpha()
                       and all(freq[t[8]] >= 2 for t in chunk)
                       and not (d == "Kopp" and any(t[8] in {"53", "54"} for t in chunk)))
            if certain:
                rebuilt = old if d == "74" else {**vote(data, a["proposal"], range(start, end)), **old}
                certain = all(rebuilt.get(t[8]) == t[10] for t in chunk)
            assert token == span["reading"] and certain == (span["counted"] == "1"), (d, token)
            if certain:
                assert token.strip(".,").lower() == raw
            else:
                assert re.fullmatch(r"\[(?:\?[А-Яа-яЁё.-]+|…)\][.,…]?", token), token
            out.append((chunk, token, certain))
        start = end
    assert start == len(data) and next(russian, None) is None
    english = body(d + "/en.txt")
    assert english.count("[") == english.count("]") == sum(not ok for _, _, ok in out)
    return out


def histogram(guesses, observed):
    """Exact hit distribution over permutations of labelled signs within one column."""
    n = len(guesses)

    @lru_cache(None)
    def rec(used):
        j = used.bit_count()
        if j == n:
            return (1,)
        counts = [0] * (n - j + 1)
        for k, value in enumerate(observed):
            if not used & (1 << k):
                hit = guesses[j] != "?" and guesses[j] == value
                for h, count in enumerate(rec(used | (1 << k))):
                    counts[h + hit] += count
        return tuple(counts)
    return rec(0)


def prediction(d, data, a):
    assert [t[5] for t in sorted(data, key=lambda t: t[4]) if t[9] == "test"] == [
        i for lo, hi in RESERVES[d] for i in range(lo, hi)]
    assert a["dev"] == "".join("?" if t[9] == "test" else t[10] for t in data)
    assert a["transmitted_columns"] == ORDERS[d]["columns"]
    assert sorted(t[0] for t in data if t[9] == "test") == sorted(p for _, p, _ in a["forecast"])
    cols = defaultdict(list)
    hits = 0
    for (ct, pt, guess), row in zip(a["forecast"], rows(f"tests/{d}.tsv"), strict=True):
        t = data[pt]
        hit = int(guess != "?" and guess == t[10])
        assert ct == t[4] and a["proposal"][pt] == guess
        assert list(row.values()) == list(map(str, (ct, t[5], pt, t[3], t[8], guess, t[10], hit)))
        cols[t[3]].append((guess, t[10]))
        hits += hit
    dist = [1]
    for pairs in cols.values():
        hist = histogram(*zip(*pairs))
        assert sum(hist) == math.factorial(len(pairs))
        new = [0] * (len(dist) + len(pairs))
        for i, x in enumerate(dist):
            for j, y in enumerate(hist):
                new[i + j] += x * y
        dist = new
    return hits, len(a["forecast"]), Fraction(sum(dist[hits:]), sum(dist))


def blind(d, data, a):
    """Use the first visual calls. Do not place missing digits inside short groups."""
    answers = {(r["source"], int(r["digit_row"]), int(r["group_in_row"])):
               r["copy_as_seen"].replace(".", "") for r in rows("tests/blind.tsv")}
    pos = {}
    group = 0 if d == "1314" else 1
    for line in read(d + "/cipher.txt").splitlines():
        if d != "Kopp" and line.startswith("⟨") and "p. " in line:
            page = re.search(r"p\. (\d+)", line)[1]
            source = "CAW I.301.8.663/" + ("2" if d == "1314" else "1") + " p." + page
            row = 0
        elif d == "Kopp" and line.startswith("⟨"):
            source, row = "M316-041-0544 block 2", 0
        else:
            row += 1
            for j, _ in enumerate(re.sub("⟨[^⟩]*⟩", "", line).split(), 1):
                pos[group] = (source, row, j)
                group += 1

    def digit(address):
        field, offset = map(int, address.split(".")[-2:])
        value = answers[pos[field]]
        return value[offset - 1] if len(value) == 5 else "?"

    pred = {pt: g for ct, pt, g in a["other_masked"] + a["forecast"]}
    result = Counter()
    for t in data:
        if "?" not in t[8]:
            continue
        sign = digit(t[6]) + digit(t[7])
        if not sign.isdigit():
            result["unresolved"] += 1
        else:
            assert all(x in ("?", y) for x, y in zip(t[8], sign))
            status = "unassigned" if sign not in KEYS[d] else "hit" if KEYS[d][sign] == pred[t[0]] else "miss"
            result[status] += 1
    return dict(result)


def alternatives():
    def indices(data):
        return [t[5] for t in data]
    for d in ("74", "Kopp"):
        order = ORDERS[d]["columns"]
        orig = indices(route(d))
        if d == "74":
            for k, check in [("equivalent28", orig), ("shifted28", [-1] + orig[:-1])]:
                assert indices(route(d, ORDERS[d][k], [28, 113])) == check
        else:
            assert indices(route(d, [(c - 1) % 16 for c in order])) == orig[1:] + [-1]
    a = json.loads(read("tests/Kopp.json"))
    affected = [t for t in route("Kopp") if t[8] in {"53", "54"}]
    assert len(affected) == 12
    for r, t in zip(rows("Kopp/alternatives.tsv"), affected, strict=True):
        alt = "3" + t[8][1]
        assert (int(r["pt"]), r["first"], r["last"], r["locked"]) == (t[0], t[6], t[7], t[8])
        assert (r["alternative"], r["literal"], r["alternate_value"], r["proposal_letter"]) == (
            alt, t[10], KEYS["Kopp"][alt], a["proposal"][t[0]])
        part, field, offset = t[6].split(".")
        g = body("Kopp/cipher.txt").split()[[0, 45, 67, 89][int(part[1]) - 1] + int(field) - 1]
        assert g == r["field"] and g[int(offset) - 1] == "5"


def audit():
    for line in read("SHA256SUMS.txt").splitlines():
        digest, name = line.split("  ")
        b = (ROOT / name).read_bytes()
        assert hashlib.sha256(b if name.endswith(".gz") else b.replace(b"\r", b"")).hexdigest() == digest, name
    alternatives()
    profile = json.loads(read("profile.json"))
    out = profile["outcome"]
    result = []
    val = []
    counted = total = 0
    for d in ORDERS:
        data = route(d)
        assert [list(map(str, t)) for t in data] == [list(r.values()) for r in rows(d + "/pairs.tsv")]
        freq = Counter(t[8] for t in data if t[8].isdigit())
        assert freq == Counter({r["sign"]: int(r[d]) for r in rows("key.tsv")})
        if val:
            val.append("boundary\t?")
        val.extend(t[8] + "\t" + t[10] for t in data)
        doc = next(r for r in profile["documents"] if r["id"] == d)
        assert doc["length"]["tokens"] == len(body(d + "/cipher.txt").split()) - int(d == "Kopp")
        text = next(r for r in out["texts"] if r["doc"] == d)
        spans = edition(d)
        n = len(spans)
        sure = sum(ok for chunk, token, ok in spans)
        assert (n, n - sure, round(sure/n, 6)) == (text["cipher_words"], text["holes"], text["read_share"])
        if text["state"] == "read in part":
            counted += sure
            total += n
        a = json.loads(read(f"tests/{d}.json"))
        hits, attempts, tail = prediction(d, data, a)
        result.append(f"{d}: {sure}/{n} words, {hits}/{attempts} forecasts, tail {tail}, blind {blind(d, data, a)}")
    assert val == [s for s in read("validation.tsv").splitlines() if not s.startswith("#")]
    assert (counted, total) == (27, 108) and out["fraction_read"] == counted / total
    return "\n".join(result)


# Each aligned word has its own label, so holes cannot swallow a neighbour.
# The shared comparator folds ASCII only. Send an injective two-letter code
# per Cyrillic letter, as in SIRIUS. A hole covers every unit of its span.
def ascii_pair(c):
    block, off = divmod(ord(c) - ord("а"), 16)
    return "ab"[block] + "abcdefghklmnopqr"[off]


def aligned():
    for d in ORDERS:
        for chunk, token, sure in edition(d):
            label = f"{d} pt {chunk[0][0]}"
            units = [(r[8], ascii_pair(r[10]) if r[10].isalpha() else None) for r in chunk]
            value = ("".join(map(ascii_pair, token.strip(".,").lower())) if sure else
                     "".join("#" * len(v or "#") for _, v in units))
            yield label, [units], value


def mechanical():
    return [(k, units) for k, units, _ in aligned()]


def reading():
    audit()
    return {k: v for k, _, v in aligned()}


if __name__ == "__main__":
    print(audit())
