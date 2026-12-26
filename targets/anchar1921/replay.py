"""ANCHAR, 1921. Python 3.10+. No search or external data needed."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv and wires.json", transcription="texts/*/cipher.txt + scan.tsv",
               reading="texts/*/division.txt → ru.txt")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def table(name):
    return list(csv.DictReader(read(name).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))


WIRES = json.loads(read("wires.json"))
RESERVE = json.loads(read("reserve.json"))
SCAN = table("scan.tsv")
FROZEN = {r["pair"]: r["frozen"] for r in table("key.tsv")}
KEY = {r["pair"]: r["extended"] for r in table("key.tsv")}
assert set(KEY) == {f"{i:02}" for i in range(100)}
assert sum(v != "?" for v in FROZEN.values()) == 77
assert sum(v != "?" for v in KEY.values()) == 96
assert KEY["83"] == "бе" and FROZEN["83"] == "?"
KEY95 = {**KEY, "83": "?"}
assert all(v == "?" or v == KEY[k] for k, v in FROZEN.items())
assert not any(r["extended"] != "?" and r["extended"] == r["SWET_RU"] for r in table("key.tsv"))
assert len(SCAN) == 25 and set(RESERVE) == {k for k, w in WIRES.items() if w["split"] == "reserve"}


def fields(doc, witness=False, collated=True):
    name = "witness" if witness else "cipher"
    lines = read(f"texts/{doc}/{name}.txt").splitlines()
    raw = " ".join(s for s in lines if not s.startswith("#")).split()
    assert all(re.fullmatch("[0-9?]{5}", g) for g in raw)
    if witness:
        return raw
    g = [x for i, x in enumerate(raw, 1) if i not in WIRES[doc]["omit"]]
    if collated:
        for row in SCAN:
            if row["doc"] != doc:
                continue
            i, j = (int(x) - 1 for x in row["field.digit"].split("."))
            assert g[i][j] == "?"
            digit = row["read"][row["masked"].index("?")]
            g[i] = g[i][:j] + digit + g[i][j+1:]
    return g


def positions(order, n):
    assert sorted(order) == list(range(len(order))) and n % 2 == 0
    return [i for column in order for i in range(column, n, len(order))]


def payload(g):
    # Keep the final group. Two preceding groups and ten middle figures are indicators.
    return [(i, j) for i in range(1, len(g)) if i not in (len(g)-3, len(g)-2)
            for j in range(5) if i > 10 or j != 2]


def decode(doc, witness=False, collated=True, order=None):
    g = fields(doc, witness, collated)
    w = WIRES[doc]
    n = w["digits"]
    slots = payload(g)
    assert 0 <= len(slots) - n <= 4
    route = positions(order or w["order"], n)
    row = [None] * n
    for pos, (i, j) in zip(route, slots[:n], strict=True):
        row[pos] = g[i][j], f"{i+1}.{j+1}"
    # Re-encipher, retaining the opener, indicators and final fill in situ.
    check = [list(s) for s in g]
    for i, j in slots[:n]:
        check[i][j] = "_"
    for (i, j), p in zip(slots[:n], route, strict=True):
        check[i][j] = row[p][0]
    assert ["".join(s) for s in check] == g
    return [(a+b, x, y) for (a, x), (b, y) in zip(row[::2], row[1::2], strict=True)]


def literal(tape, key=KEY):
    return "".join(key.get(p, "?") for p, _, _ in tape)


def project(path, text, write):
    if write:
        (ROOT / path).write_text(text, encoding="utf-8")
    else:
        assert read(path) == text, path


def extension(doc, tape, write):
    """Diagnostic alternatives only. Keep every visible digit in the main replay."""
    alt = list(tape)
    if doc == "M43-0438_02":
        groups = fields(doc)
        raw = "".join(groups[i][j] for i, j in payload(groups))[:192]
        assert raw[104:112] == raw[160:168] == "91268764"
        assert WIRES[doc]["order"][13] == 18 and WIRES[doc]["order"][20] == 19
        for i in range(9, len(tape), 12):
            pair, x, y = tape[i]
            assert pair[0] == pair[1]
            alt[i] = pair[0]+"?", x, y
        label = "mask second copy"
    elif doc == "M46-1127_B":
        groups = fields(doc)
        assert groups[:31] == ["?????"]*31 and groups[103] == "00469"
        assert sum("?" in p for p, _, _ in tape) == 140
        for i, old, new, coord in [(59, "69", "99", "104.4"), (74, "92", "62", "104.5")]:
            pair, x, y = tape[i]
            assert (pair, x) == (old, coord)
            alt[i] = new, x, y
        label = "conjecture 00496"
    else:
        return
    lines = ["input\ttable\tliteral"]
    for tag, variant in [("as transmitted", tape), (label, alt)]:
        for size, key in [(77, FROZEN), (95, KEY95), (96, KEY)]:
            lines.append(f"{tag}\t{size}\t{literal(variant, key)}")
    project(f"texts/{doc}/variants.tsv", "\n".join(lines)+"\n", write)


def decrypt(write=False):
    validation = ["# model: ru-dvp-vi", "# source: texts/*/pairs.tsv, extended column, primary receptions"]
    for k, w in WIRES.items():
        prefix = f"texts/{k}/"
        tape = decode(k)
        extension(k, tape, write)
        before = decode(k, collated=False)
        changed = {i for i, (a, b) in enumerate(zip(before, tape, strict=True), 1) if a != b}
        assert changed == {int(r["pair"]) for r in SCAN if r["doc"] == k}
        for r in SCAN:
            if r["doc"] == k:
                i = int(r["pair"]) - 1
                assert before[i][0] == r["masked"] and tape[i][0] == r["read"]
                assert r["field.digit"] == tape[i][1 + r["masked"].index("?")]
                assert FROZEN[r["read"]] == r["frozen"]
        if k in RESERVE:
            h = RESERVE[k]
            initial = decode(k, collated=False, order=h["original_order"])
            assert literal(initial, FROZEN) == h["original_literal77"]
            assert len(h["shuffled_scores"]) == 19 and max(h["shuffled_scores"]) < h["score"]
            refit = h["refit"]
            alt = decode(k, collated=False, order=refit["real_order"])
            assert literal(alt, FROZEN) == refit["real_literal77"]
            assert literal(alt) == literal(before)
            for kind, count in [("SHUF", 50), ("RTAB", 50), ("FTAB", 30)]:
                stats = refit["nulls"][kind]
                assert stats["n"] == count and stats["ge"] == 0 and stats["max"] < refit["real_score"]
        collated = fields(k)
        project(prefix+"collated.txt", "\n".join(" ".join(collated[i:i+10])
                                               for i in range(0, len(collated), 10)) + "\n", write)
        validation.append("# " + k)
        rows = ["index\tleft\tright\tmasked\tpair\tfrozen\textended"]
        for i, (p, x, y) in enumerate(tape, 1):
            v = KEY.get(p, "?")
            rows.append(f"{i}\t{x}\t{y}\t{before[i-1][0]}\t{p}\t{FROZEN.get(p, '?')}\t{v}")
            validation.append(p + "\t" + ("?" if v == '"' else v))
        validation.append("boundary\t?")
        project(prefix+"pairs.tsv", "\n".join(rows)+"\n", write)
        project(prefix+"literal.txt", literal(tape)+"\n", write)
        if "witness" in w:
            second = decode(k, witness=True)
            variants = ["index\tprimary\tvalue\tsecond\tvalue2\tleft2\tright2"]
            for i, ((a, _, _), (b, x, y)) in enumerate(zip(tape, second, strict=True), 1):
                variants.append(f"{i}\t{a}\t{KEY.get(a, '?')}\t{b}\t{KEY.get(b, '?')}\t{x}\t{y}")
            same = sum(a == b and a.isdigit() for (a, _, _), (b, _, _) in zip(tape, second))
            assert same == {"ARAP177": 141, "N224d": 149}[k]
            project(prefix+"collation.tsv", "\n".join(variants)+"\n", write)
            project(prefix+"witness-literal.txt", literal(second)+"\n", write)
        print(k, len(tape), "pairs,", len(changed), "scan readings,", literal(tape).count("?"), "open")
    project("validation.tsv", "\n".join(validation)+"\n", write)


def fold(s):
    return re.sub("[^а-я?]", "", s.lower().replace("й", "и").replace("ё", "е").replace("э", "е"))


def edition(doc):
    """Each source→reading entry is one word. No source letters silently disappear."""
    w = WIRES[doc]
    items, lines = [], []
    for line in read(f"texts/{doc}/division.txt").splitlines():
        words = []
        for token in line.split():
            a, arrow, b = token.partition("→")
            if not arrow:
                b = a
            src = fold(a)
            marked = "[" in b
            assert b.count("[") == b.count("]") == int(marked)
            assert marked or (src and src == fold(b.rstrip("?")) and "?" not in src), (doc, token)
            assert "?" not in b.rstrip("?") or marked
            words.append(b)
            items.append((src, marked))
        lines.append(" ".join(words))
    got = "".join(x for x, _ in items)
    want = fold(literal(decode(doc)))
    if want != got:
        i = next((i for i, (x, y) in enumerate(zip(got, want)) if x != y), min(len(got), len(want)))
        raise ValueError((doc, i, got[max(0, i-10):i+25], want[max(0, i-10):i+25]))
    ru = "⟨"+w["header"]+"⟩\n\n" + "\n".join(lines) + "\n\n⟨"+w["footer"]+"⟩\n"
    return ru, items


def counts(k):
    items = edition(k)[1]
    n, h = len(items), sum(marked for _, marked in items)
    floor = n < 40 and h <= 2 and 20*h > n
    state = "read" if 20*h <= n or floor else "read in part"
    if k == "M46-1127_B":
        state = "decoded, not read"  # Fragmentary clauses, no continuous sentences.
    return dict(cipher_words=n, holes=h, read_share=round(1-h/n, 6), state=state,
                **({"floor_used": True} if floor else {}))


def digest(path):
    b = (ROOT / path).read_bytes()
    return hashlib.sha256(b if path.endswith(".gz") else b.replace(b"\r", b"")).hexdigest()


def audit(write=False):
    decrypt(write)
    rows = ["doc\twords\tholes\tshare\tstate"]
    for doc, w in WIRES.items():
        project(f"texts/{doc}/ru.txt", edition(doc)[0], write)
        en = read(f"texts/{doc}/en.txt")
        assert en.startswith("⟨"+w["header"]+"⟩") and en.rstrip().endswith("⟨"+w["footer"]+"⟩")
        assert en.count("[") == en.count("]") > 0
        c = counts(doc)
        rows.append(f"{doc}\t{c['cipher_words']}\t{c['holes']}\t{c['read_share']}\t{c['state']}")
    project("extent.tsv", "\n".join(rows)+"\n", write)
    if write:
        return
    prof = json.loads(read("profile.json"))
    o = prof["outcome"]
    assert [t["doc"] for t in o["texts"]] == list(WIRES)
    for d, t in zip(prof["documents"], o["texts"], strict=True):
        k = t["doc"]
        assert all(t[key] == v for key, v in counts(k).items())
        assert d["id"] == k and d["read"] == ("not read" if t["state"] == "decoded, not read" else t["state"])
        assert d["length"]["tokens"] == len(fields(k)) + len(WIRES[k]["omit"])
    counted = [t for t in o["texts"] if t["state"] in ("read", "read in part")]
    total = sum(t["cipher_words"] for t in counted)
    holes = sum(t["holes"] for t in counted)
    assert round(1-holes/total, 6) == o["fraction_read"]
    print(total-holes, "of", total, "cipher words,", holes, "holes")
    for line in read("SHA256SUMS.txt").splitlines():
        value, path = line.split("  ", 1)
        assert digest(path) == value, path


# The shared comparator retains only ASCII. Encode each Russian letter with
# two ASCII letters outside its folded pairs. One # represents an open sign.
def transport(s):
    out = ""
    for ch in fold(s):
        if ch == "?":
            out += "#"
        else:
            n = ord(ch) - ord("а")
            out += "ab"[n // 16] + "abcdefghklmnopqr"[n % 16]
    return out


def mechanical():
    return [(k, [[(p, transport(KEY.get(p, "?")) if KEY.get(p, "?") != "?" else None)
                 for p, _, _ in decode(k) if KEY.get(p) not in ('.', '"')]]) for k in WIRES]


def reading():
    audit()
    # Project each bracket in ru.txt onto its exact literal span in division.txt.
    return {k: " ".join("["+"#"*len(transport(x))+"]" if marked else transport(x)
                        for x, marked in edition(k)[1] if x) for k in WIRES}


if __name__ == "__main__":
    audit("--write" in sys.argv)
