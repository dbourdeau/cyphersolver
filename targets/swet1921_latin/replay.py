"""Replay each primary reception and the supplementary copies. Python 3.10+."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key="key.tsv, orders.tsv, wires.json", transcription="texts/*/cipher.txt",
               reading="texts/*/division.txt and reading.txt")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(path):
    return csv.DictReader(read(path).splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)


def project(path, content, write):
    if write:
        (ROOT / path).write_text(content, encoding="utf-8")
    elif content != read(path):
        raise ValueError(path)


WIRES = json.loads(read("wires.json"))
ORDERS = {r["indicator"]: list(map(int, r["columns"].split())) for r in rows("orders.tsv")}
KEY = {r["pair"]: r["value"] for r in rows("key.tsv")}
DEC = {s: str(i) for i, line in enumerate(read("decimal.txt").splitlines()) for s in line.split()}
assert len(DEC) == len(KEY) == 100
assert hashlib.sha256(read("alphabet.txt").encode()).hexdigest() == (
    "73f9d967d77cd4911bbd863e52bc4e079c29c6656a639776a9e52020537bad89")
assert [KEY[f"{i:02}"] for i in range(100)] == read("alphabet.txt").split()


def folder(n):
    return "parallel/376/" if n == "376" else f"texts/{n}/"


def groups(n, file="cipher"):
    return [g for line in read(folder(n) + file + ".txt").splitlines()
            if not line.startswith("#") for g in line.split()]


def indicators(g):
    early = "".join(f[2] for f in g[1:11])
    late = g[-3] + g[-2]

    def label(s):
        return DEC.get(s[:2], "?") + DEC.get(s[2:4], "?") + s[4]

    return early, late, *map(label, (early[:5], late[5:], early[5:], late[:5]))


def decode(n, file="cipher"):
    """Pair number, digit addresses including opener as field 1, pair and value."""
    w = WIRES[n]
    fields = list(enumerate(groups(n, file), 1))
    early655 = n == "655" and file == "earlier"
    for op in sorted([] if early655 else w["edits"].split(), key=lambda x: int(re.match(r".(\d+)", x)[1]), reverse=True):
        act, j, count, supplied = re.fullmatch(r"([DI])(\d+)(?:\+(\d+))?(?:=(.*))?", op).groups()
        j, count = int(j), int(count or 1)
        if act == "D":
            del fields[j - 1:j - 1 + count]
        else:
            extra = supplied.split(",") if supplied else ["?????"] * count
            fields[j:j] = [(f"I{j}:{i}", s) for i, s in enumerate(extra, 1)]
    src = []
    for i, (label, field) in enumerate(fields):
        assert re.fullmatch("[0-9?]{5}", field), (n, label, field)
        if i in (0, len(fields) - 3, len(fields) - 2):
            continue
        src.extend((f"{label}.{d}", c) for d, c in enumerate(field, 1) if i > 10 or d != 3)
    size, order = w["digits"], ORDERS[w["order"]]
    if early655:
        # The original development fit removed ten consecutive stripped digits.
        del src[475:485]
    assert len(src) == size + w["fill"] and size % 2 == 0, n
    assert sorted(order) == list(range(len(order)))
    grid = [None] * size
    for j, v in zip((i for col in order for i in range(col, size, len(order))), src[:size], strict=True):
        grid[j] = v
    assert [v for col in order for v in grid[col::len(order)]] == src[:size]
    for i, ((a, x), (b, y)) in enumerate(zip(grid[::2], grid[1::2], strict=True), 1):
        yield i, a, b, x + y, KEY.get(x + y, "?") if i >= w["first"] else "-"


def tape(n, file="cipher"):
    return [row for row in decode(n, file) if row[-1] != "-"]


def collation(write):
    lines = ["doc\tfield\tearlier\tfirst_pass\tedition"]
    for n in ("202", "407", "655"):
        early, final = groups(n, "earlier"), groups(n)
        initial = ["-"] * len(early)
        if n != "655":
            page = read(folder(n) + "page-lines.txt")
            initial = [s for s in page.split() if s not in ("00025", "00050", "00075", "00700")]
        for i, (old, seen, value) in enumerate(zip(early, initial, final, strict=True), 1):
            if old != value or seen not in (value, "-"):
                lines.append(f"{n}\t{i}\t{old}\t{seen}\t{value}")
    project("collation.tsv", "\n".join(lines) + "\n", write)


def decrypt(write=False):
    valid = ["# model: swet-de-fr", "# source: all Latin passages except parallel 376, once each"]
    ix = ["doc\tcatalogue\tsources\tfirst_pair\torder\twidth\tdigits\tfill\topen\tearly\tlate\ta\tb\tc\te"]
    for n, w in WIRES.items():
        for file in ["cipher"] + (["644"] if n == "649b" else []):
            full = list(decode(n, file))
            prefix = folder(n) + ("" if file == "cipher" else "644-")
            literal = "".join(t[-1] for t in full if t[-1] != "-")
            project(prefix + "literal.txt", literal + "\n", write)
            trace = ["pair\tfirst\tsecond\tsign\tvalue"] + ["\t".join(map(str, t)) for t in full]
            project(prefix + "pairs.tsv", "\n".join(trace) + "\n", write)
            if file != "cipher" or n == "376":
                continue
            k = w["order"]
            ix.append("\t".join(map(str, (n, ", ".join(map(str, w["catalogue"])), " · ".join(w["sources"]),
                                        w["first"], k, len(ORDERS[k]), w["digits"], w["fill"],
                                        literal.count("?"), *indicators(groups(n))))))
            valid.extend(sign + "\t" + (v if v.isalpha() else "?") for _, _, _, sign, v in full if v != "-")
            valid.append("break\t?")
    project("catalogue.tsv", "\n".join(ix) + "\n", write)
    project("validation.tsv", "\n".join(valid) + "\n", write)


def split_words(n):
    """Each slot retains its literal source, including stops. Only brackets can replace it."""
    for token in read(folder(n) + "division.txt").split():
        raw, sep, suggestion = token.partition("~")
        if sep:
            word = suggestion.rstrip(".,!?")
            suffix = suggestion[len(word):]
            yield raw.lower(), ("[" + word + "]" if word else "[…]") + suffix, True
        else:
            assert "?" not in raw and "[" not in raw, token
            yield re.sub("[^a-z.]", "", raw.lower().replace("|", ".")), raw.replace("|", ""), False


def edition(n):
    items = list(split_words(n))
    src = "".join(x for x, _, _ in items)
    ref = "".join(t[-1] for t in tape(n))
    if src != ref:
        i = next((i for i, (x, y) in enumerate(zip(src, ref)) if x != y), min(len(src), len(ref)))
        raise ValueError((n, i, src[i:i+35], ref[i:i+35]))
    w = WIRES[n]
    lines = ["⟨" + w["heading"] + "⟩"]
    if w["first"] > 1:
        lines.append(f"⟨1–{w['first'] - 1} · RU · swet1921⟩")
    body = " ".join(y for _, y, _ in items)
    if n == "475":
        body = body.replace("S [il] n est", "S’[il] n’est").replace("J enverrai", "J’enverrai")
    lines.append(body)
    if w["signature"]:
        lines.append("⟨" + w["signature"] + "⟩")
    holes = sum(h for _, _, h in items)
    counts = dict(cipher_words=len(items), holes=holes, read_share=round(1 - holes / len(items), 6))
    return "\n\n".join(lines) + "\n", counts


def digest(path):
    data = (ROOT / path).read_bytes()
    return hashlib.sha256(data if path.endswith(".gz") else data.replace(b"\r", b"")).hexdigest()


def audit(write=False):
    decrypt(write)
    collation(write)
    counts = {}
    for n in WIRES:
        if n == "376":
            continue
        text, counts[n] = edition(n)
        project(folder(n) + "reading.txt", text, write)
        en = read(folder(n) + "en.txt")
        assert en.strip() and en.count("[") == en.count("]") > 0
    counted = [c for n, c in counts.items() if n not in ("347", "742")]  # decoded, not read
    total = sum(c["cipher_words"] for c in counted)
    holes = sum(c["holes"] for c in counted)
    assert (total - holes, total) == (689, 948)
    if not write:
        out = json.loads(read("profile.json"))["outcome"]
        assert len(out["texts"]) == len(counts) == 17
        assert {t["doc"] for t in out["texts"]} == set(counts)
        for t in out["texts"]:
            assert all(t[k] == v for k, v in counts[t["doc"]].items())
        assert out["fraction_read"] == round(1 - holes / total, 6)
        for line in read("SHA256SUMS.txt").splitlines():
            value, file = line.split("  ", 1)
            assert digest(file) == value, file
    print(f"{len(counts)} readings, {len(counted)} counted, {total - holes}/{total} words, {holes} holes")
    return counts


def mechanical():
    return [(n, [[(s, None if v == "?" else v) for _, _, _, s, v in tape(n) if v != "."]])
            for n in WIRES if n != "376"]


def reading():
    # The exact-literal check above ties each restoration to its full source span.
    # Keep that span in the alignment, masking only the editorial words.
    result = {}
    for n in audit():
        words = []
        for raw, word, hole in split_words(n):
            letters = raw.replace(".", "")
            words.append("[" + "#" * len(letters) + "]" if hole else word)
        result[n] = " ".join(words)
    return result


if __name__ == "__main__":
    audit("--write" in sys.argv)
