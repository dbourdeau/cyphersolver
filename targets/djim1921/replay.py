"""Replay the DJIM figures, local predictions and strict word counts. Python 3.10+."""
import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from pathlib import Path
from statistics import fmean, pstdev

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv and orders.json", transcription="1314, Kopp, 74, 91: cipher.txt",
               reading="1314, Kopp, 74, 91: ru.txt (mask bracketed words), extent.tsv")
# Intervals are in the received stream, before inserting hypothesized losses.
RESERVES = {"1314": [(150, 162), (315, 327)], "Kopp": [(73, 84), (273, 284)],
            "74": [(101, 112), (381, 392)], "91": [(165, 172), (353, 360)]}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter="\t"))


def body(name):
    return re.sub("⟨[^⟩]*⟩", "", read(name).split("## Reading")[-1])


ORDERS = json.loads(read("orders.json"))


def replay_key(column):
    # The historical forecasts, literals and validation encoded separator 39 as х.
    # Restore only that token for replay. The display key records its likely function.
    return {r["sign"]: "х" if (r["sign"], r[column]) == ("39", "|") else r[column]
            for r in rows("key.tsv") if r[column] != "_"}


KEYS = {d: replay_key("initial" if d == "1314" else "expanded") for d in ORDERS}
ARCHIVE = replay_key("historical")


def previous_fields(d):
    """Undo just the recorded changes for the original prediction tests."""
    lines = [s.split() for s in body(d + "/cipher.txt").splitlines() if s.split()]
    changes = set()
    groups = set()
    split = set()
    earlier = body("91/second.txt").splitlines() if d == "91" else None
    for r in rows("tests/digits.tsv"):
        if r["doc"] != d:
            continue
        i, j, k = (int(r[field]) - 1 for field in ("line", "group", "digit"))
        old, new = r["previous"], r["current"]
        assert lines[i][j][k] == new[k]
        if earlier:
            assert earlier[i].split()[j][k] == r["second"]
        votes = [old[k], r["Carbon"]]
        if r["confidence"] != "low":
            votes.append(r["Claude"])
        assert votes.count(r["main"]) >= 2
        assert new[k] == (r["main"] if r["shape"] == "?" else r["shape"])
        if old[k] != new[k]:
            assert new[k] == r["Claude"] == r["Codex"] and r["confidence"] != "low"
            if r["Carbon"] != new[k]:
                split.add((i+1, j+1, k+1))
            changes.add((i, j, k))
            groups.add((i, j))
            lines[i][j] = lines[i][j][:k] + old[k] + lines[i][j][k+1:]
    assert split == ({(5, 5, 5), (12, 12, 3)} if d == "Kopp" else {(9, 4, 2), (9, 6, 1)})
    assert (len(changes), len(groups)) == ((19, 18) if d == "Kopp" else (13, 13))
    for r in rows("tests/digits.tsv"):
        if r["doc"] == d:
            assert lines[int(r["line"])-1][int(r["group"])-1] == r["previous"]
    return [word for line in lines for word in line]


def strips(d, second=False, historical=False):
    """Return the digits to pair, with source field and digit addresses."""
    g = body(d + ("/second.txt" if second else "/cipher.txt")).split()

    if historical and d in ("Kopp", "91"):
        assert not second
        g = previous_fields(d)

    def digits(fields):
        return [(a, f"{j}.{k}") for j, word in fields for k, a in enumerate(word, 1)]

    if d == "91":
        assert len(g) == 188 and (g[0], g[-1]) == ("31403", "29430")
        assert g[14:28] == g[29:43] and (g[28], g[43]) == ("17121", "17122")
        retained = g[:14] + g[29:-1]
        # F1 gives every field five positions. Mask any pair touching a damaged field.
        assert [i for i, w in enumerate(retained) if not re.fullmatch("[0-9]{5}", w)] == [
            60, 91, 92, 122, 137, 150]
        return [digits((i, w if re.fullmatch("[0-9]{5}", w) else "?????")
                       for i, w in enumerate(retained))]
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


def route(d, order=None, gaps=None, second=False, historical=False):
    """Strip checks, pair intact digits and put each column back into place."""
    key = ARCHIVE if historical and d != "1314" else KEYS[d]
    cols = order or ORDERS[d]["columns"]
    width = len(cols)
    assert sorted(cols) == list(range(width))
    wire = []
    received = 0
    for strip, lost in zip(strips(d, second, historical), gaps or ORDERS[d]["loss_after_strip"], strict=True):
        for (a, x), (b, y) in zip(strip[::2], strip[1::2], strict=True):
            wire.append((received, "--" if d == "91" and "?" in a + b else a + b, x, y))
            received += 1
        wire.extend([(-1, "--", "-", "-")] * lost)
    # Physical columns covered by the short final row receive one extra pair.
    positions = ((rank, pt) for rank, col in enumerate(cols) for pt in range(col, len(wire), width))
    cells = [None] * len(wire)
    for ct, (rank, pt) in enumerate(positions):
        rx, sign, first, last = wire[ct]
        row, col = divmod(pt, width)
        held = any(a <= rx < b for a, b in RESERVES[d])
        kind = ("test" if held else "loss" if rx < 0 else
                "edge" if d == "91" and rx in (172, 352) else
                "development" if sign.isdigit() else "masked")
        cells[pt] = (pt, row, col, rank, ct, rx, first, last, sign, kind, key.get(sign, "?"))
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
    a = json.loads(read(f"tests/{d}.json")) if d != "91" else None
    old = {} if d == "1314" else KEYS["1314"] if d == "Kopp" else KEYS["Kopp"]
    if a is not None:
        assert (KEYS[d] if d == "1314" else ARCHIVE) == a["table"]
    if d == "91":
        second = route(d, second=True)
    if d in ("1314", "Kopp"):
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
        if a is not None:
            assert word == a["proposal"][start:end]
        else:
            word = word.lower().replace("й", "и")
        assert span["test_hits"] == (",".join(str(i) for i in range(start, end) if i in tests) or "-")
        role = span["role"]
        if role == "service":
            assert span["reading"] == "-" and span["counted"] == "0"
        else:
            token = next(russian)
            certain = (role == "body" and len(word) >= 3 and raw == word and word.isalpha()
                       and all(freq[t[8]] >= 2 for t in chunk)
                       and not (d == "Kopp" and any(t[8] in {"53", "54"} for t in chunk)))
            if d == "91":
                # No votes from 91. Require both visual readings and the conservative table.
                certain = (certain and all(t[8] not in {"07", "32", "35", "53", "54", "60"}
                                           for t in chunk)
                           and raw == "".join(t[10] for t in second[start:end]))
            if certain:
                rebuilt = old if d in ("74", "91") else {**vote(data, a["proposal"], range(start, end)), **old}
                certain = all(rebuilt.get(t[8]) == t[10] for t in chunk)
            assert token == span["reading"] and certain == (span["counted"] == "1"), (d, token)
            if certain:
                assert token.strip(".,").lower().replace("й", "и") == raw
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


def grid91():
    """Recount the planned and post hoc ranks from the saved fits, separately by null."""
    samples = rows("tests/91-grid.tsv")
    labels = [f"{f}-{k}-{w}" for f in ("F1", "F2") for k in ("T", "Tc") for w in range(8, 46)]
    real = samples[0]
    assert real["sample"] == "real" and max(labels, key=lambda j: float(real[j])) == "F2-Tc-45"
    for family, expected in (("n1", .70), ("n2", .06)):
        group = [real] + [r for r in samples if r["sample"].startswith(family)]
        assert len(group) == 100

        def tail(values):
            return sum(v >= values[0] for v in values) / len(values)

        scores = [[float(r[j]) for j in labels] for r in group]
        assert tail(list(map(max, scores))) == expected
        if family == "n1":
            assert tail([int(r["W"]) for r in group]) == 1.0
        # F1 with the full table is the first block of 38 widths.
        assert 4 * tail([max(row[:38]) for row in scores]) == .04
        standardized = []
        for col in zip(*scores):
            mean, sd = fmean(col), pstdev(col)
            standardized.append([(x - mean) / sd for x in col])
        maxima = [max(row) for row in zip(*standardized)]
        assert standardized[labels.index("F1-T-17")][0] == maxima[0]
        assert tail(maxima) == .01


def sensitivity91(data, second=False, historical=False):
    """Exclude pairs touching 33014. Preserve raw and decoded repeats, including the edges."""
    wire = sorted(data, key=lambda t: t[4])
    key = ARCHIVE if historical else KEYS["91"]
    guesses = {}
    columns = defaultdict(list)
    for r in rows("tests/91.tsv"):
        j = int(r["wire"])
        t = wire[j]
        assert (j, t[0], t[3]) == (int(r["received"]), int(r["pt"]), int(r["rank"]))
        guesses[j] = r["guess"]
        if not second:
            assert (t[8], t[10]) == (r["sign"], r["result"])
        assert int(r["match"]) == int(guesses[j] == t[10])
    assert sorted(guesses) == [t[4] for t in wire if t[9] == "test"]
    for j in sorted(guesses):
        if j not in (357, 358, 359):
            columns[wire[j][3]].append(j)
    dist = Counter({0: 1})
    hits = 0
    for indices in columns.values():
        def contacts(order):
            seq = [wire[indices[0]-1][8], *order, wire[indices[-1]+1][8]]
            return [(x == y, x in key and key[x] == key.get(y)) for x, y in zip(seq, seq[1:])]

        def score(order):
            return sum(guesses[j] == key.get(sign) for j, sign in zip(indices, order, strict=True))

        observed = [wire[j][8] for j in indices]
        hits += score(observed)
        pattern = contacts(observed)
        hist = Counter(score(q) for q in permutations(observed) if contacts(q) == pattern)
        combined = Counter()
        for i, m in dist.items():
            for j, n in hist.items():
                combined[i+j] += m*n
        dist = combined
    assert (hits, sum(map(len, columns.values())), dist.total()) == (7, 11, 21600)
    return Fraction(sum(n for h, n in dist.items() if h >= hits), dist.total())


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
    fields = previous_fields("Kopp")
    previous = route("Kopp", historical=True)
    current = route("Kopp")
    assert {**vote(previous, a["proposal"]), **KEYS["1314"]} == ARCHIVE
    assert KEYS["Kopp"] == {s: v for s, v in ARCHIVE.items() if s not in {"35", "53", "59"}}
    affected = [t for t in previous if t[8] in {"53", "54"}]
    assert len(affected) == 12
    for r, t in zip(rows("Kopp/alternatives.tsv"), affected, strict=True):
        now = current[t[0]]
        assert (int(r["pt"]), r["first"], r["last"], r["previous_sign"]) == (t[0], t[6], t[7], t[8])
        assert (r["sign"], r["literal"], r["proposal_letter"]) == (now[8], now[10], a["proposal"][t[0]])
        part, field, offset = t[6].split(".")
        i = [0, 45, 67, 89][int(part[1])-1] + int(field) - 1
        assert r["previous"] == fields[i]
        assert r["current"] == body("Kopp/cipher.txt").split()[i]
        assert r["alternative"] == ("34" if t[0] == 129 else "-")


def audit():
    for line in read("SHA256SUMS.txt").splitlines():
        digest, name = line.split("  ")
        b = (ROOT / name).read_bytes()
        assert hashlib.sha256(b if name.endswith(".gz") else b.replace(b"\r", b"")).hexdigest() == digest, name
    alternatives()
    grid91()
    profile = json.loads(read("profile.json"))
    out = profile["outcome"]
    result = []
    val = []
    counted = total = 0
    observed = set()
    for d in ORDERS:
        data = route(d)
        assert [list(map(str, t)) for t in data] == [list(r.values()) for r in rows(d + "/pairs.tsv")]
        freq = Counter(t[8] for t in data if t[8].isdigit())
        observed.update(freq)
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
        if d == "91":
            assert [chunk[0][0] for chunk, _, ok in spans if ok] == [
                0, 33, 103, 121, 132, 146, 171, 178, 202, 213, 264, 307, 313, 373, 405]
            tail = sensitivity91(data)
            old91 = route(d, historical=True)
            assert all(t[8:] == old91[t[0]][8:] for t in data if t[9] == "test")
            assert tail == sensitivity91(old91, historical=True)
            assert tail == sensitivity91(route(d, second=True), second=True) == Fraction(1, 2700)
            result.append(f"91: {sure}/{n} words, 7/11 sensitivity, tail {tail} (prior exposure)")
            continue
        a = json.loads(read(f"tests/{d}.json"))
        original = route(d, historical=True)
        assert all(t[8:] == original[t[0]][8:] for t in data if t[9] == "test")
        hits, attempts, tail = prediction(d, original, a)
        result.append(f"{d}: {sure}/{n} words, {hits}/{attempts} forecasts, tail {tail}, blind {blind(d, data, a)}")
    assert len(observed) == profile["system"]["distinct_symbols"]
    assert val == [s for s in read("validation.tsv").splitlines() if not s.startswith("#")]
    assert (counted, total) == (45, 175) and out["fraction_read"] == counted / total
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
            value = ("".join(map(ascii_pair, token.strip(".,").lower().replace("й", "и"))) if sure else
                     "".join("#" * len(v or "#") for _, v in units))
            yield label, [units], value


def mechanical():
    return [(k, units) for k, units, _ in aligned()]


def reading():
    audit()
    return {k: v for k, _, v in aligned()}


if __name__ == "__main__":
    print(audit())
