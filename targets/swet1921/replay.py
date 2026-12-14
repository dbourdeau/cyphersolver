"""SWET. Run directly to check files or with --write to regenerate projections."""

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "key.tsv and wires.json",
    "transcription": "texts/*/cipher.txt",
    "reading": "texts/*/division.txt → ru.txt",
}


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    data = (ROOT / name).read_bytes()
    return hashlib.sha256(data if name.endswith(".gz") else data.replace(b"\r", b"")).hexdigest()


assert digest("key.tsv") == "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"
KEY = {
    r["pair"]: r["text"]
    for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
}
WIRES = json.loads(read("wires.json"))
HELD = json.loads(read("held.json"))


def decode(n, witness="cipher"):
    """Yield each dinome with both coordinates (body group.digit, starting at 1)."""
    w = WIRES[n]
    prefix = "B_" if witness == "B" else ""
    order, fill = w[prefix + "order"], w[prefix + "fill"]
    width = len(order)
    assert sorted(order) == list(range(width)) and 0 <= fill <= 4
    text = read(f"texts/{n}/{witness}.txt")
    opener, *fields = " ".join(s for s in text.splitlines() if not s.startswith("#")).split()
    assert int(opener[0]) % 2 == 0
    body = []
    for g, field in enumerate(fields, 1):
        if n == "654" and g in (38, 39):
            assert fields[35:39] == ["34142", "82613"] * 2
            continue
        if n == "538" and g == 47:
            assert fields[45:48] == ["11333", "?????", "16130"]
            continue
        if field == "-":
            field = "?????"
        if n == "538" and g == 61:
            assert field == "1929035730"
        else:
            assert len(field) == 5
        body.extend((c, f"{g}.{d}") for d, c in enumerate(field, 1))
    seq = [
        item
        for i, item in enumerate(body)
        if not (i < 50 and i % 5 == 2) and not len(body) - 15 <= i < len(body) - 5
    ]
    seq = seq[: len(seq) - fill]
    size = len(seq)
    assert size % 2 == 0
    row = [None] * size
    positions = (i for col in order for i in range(col, size, width))
    for pos, item in zip(positions, seq, strict=True):
        row[pos] = item
    for (a, x), (b, y) in zip(row[::2], row[1::2], strict=True):
        yield x, y, a + b, KEY.get(a + b, "?")


def collate(primary):
    """Check every chosen pair against the indicated impression. Never used to score."""
    copies = {"A": primary, **{k: list(decode("627", k)) for k in ("40", "50", "B")}}
    chosen = []
    for i, r in enumerate(
        csv.DictReader(read("texts/627/collation.tsv").splitlines(), delimiter="\t"), 1
    ):
        assert int(r["A_pair"]) == i
        for name, tape in copies.items():
            j = r["B_pair"] if name == "B" else str(i)
            key = name if name in ("A", "B") else "CAW" + name
            if j != "-":
                assert tape[int(j) - 1][2] == r[key], (i, key)
        sign = r[r["chosen_from"]]
        assert r["pair"] == sign and KEY[sign] == r["text"]
        chosen.append(KEY[sign])
    assert len(chosen) == len(primary)
    return "".join(chosen)


def project(name, text, write):
    if write:
        (ROOT / name).write_text(text, encoding="utf-8")
    else:
        assert text == read(name), name


def check_repeat(primary, write):
    """Compare 627 A/B as digits before substitution or selection of readings."""
    outputs = ["witness\tpairs\tliteral"]
    for k in ("40", "50", "B"):
        t = list(decode("627", k))
        outputs.append(k + "\t" + " ".join(x[2] for x in t) + "\t" + "".join(x[3] for x in t))
    project("texts/627/copies.tsv", "\n".join(outputs) + "\n", write)
    a, b = ("".join(x[2] for x in tape) for tape in (primary, decode("627", "B")))
    # Original minimum-cost alignment, expressed by unmatched digit numbers.
    extra_a, extra_b = {139, 140, 553, 554, 555, 556}, {59, 61, 447, 448}

    def strip(s, gaps):
        return [v for i, v in enumerate(s, 1) if i not in gaps]

    aligned = list(zip(strip(a, extra_a), strip(b, extra_b), strict=True))
    known = [(x, y) for x, y in aligned if "?" not in (x, y)]
    same = sum(x == y for x, y in known)
    assert (same, len(known), len(aligned) - len(known)) == (620, 647, 17)
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            cost = int(x != y and "?" not in (x, y))
            row.append(min(prev[j] + 1, row[-1] + 1, prev[j - 1] + cost))
        prev = row
    assert prev[-1] == len(extra_a) + len(extra_b) + len(known) - same == 37


def decrypt(write=False):
    validation = ["# model: ru-caw", "# source: unamended primary transcripts in wires.json order"]
    results = {}
    for n in WIRES:
        tape = list(decode(n))
        literal = "".join(t[3] for t in tape)
        prefix = f"texts/{n}/"
        if n in HELD:
            sample = tape[165:235] if n == "627" else tape
            assert "".join(t[3] for t in sample) == HELD[n]["literal"]
            assert sum(t[3] != "?" for t in sample) == HELD[n]["known"]
        if n == "627":
            check_repeat(tape, write)
            project(prefix + "collated.txt", collate(tape) + "\n", write)
        trace = ["pair\tdigit_1\tdigit_2\tsign\toutput"]
        for i, (a, b, sign, c) in enumerate(tape, 1):
            trace.append(f"{i}\t{a}\t{b}\t{sign}\t{c}")
            validation.append(sign + "\t" + (c if c.isalpha() else "?"))
        validation.append("break\t?")
        project(prefix + "pairs.tsv", "\n".join(trace) + "\n", write)
        project(prefix + "literal.txt", literal + "\n", write)
        results[n] = literal
    project("validation.tsv", "\n".join(validation) + "\n", write)
    return results


def fold(text):
    return re.sub("[^а-я?]", "", text.lower().replace("ё", "е").replace("й", "и").replace("э", "е"))


def words(n):
    """Each editorial token consumes a specified stretch of the literal output."""
    for line in read(f"texts/{n}/division.txt").splitlines():
        for token in line.split():
            split = re.split("([=~])", token, maxsplit=1)
            if len(split) == 1:
                assert "?" not in token, token
                yield fold(token), token, "literal"
                continue
            old, mark, proposal = split
            head = "«" if old.startswith("«") else ""
            core = proposal.rstrip(".,»")
            suffix = proposal[len(core) :]
            if core == ":":
                shown = "[?:]"
            elif core:
                shown = "[" + ("?" if mark == "~" else "") + core + "]"
            elif mark == "=" and suffix == ".":
                shown, suffix = "[.]", ""
            else:
                shown = "[…]"
            kind = "hole" if shown not in ("[.]", "[?:]") else "stop?"
            yield fold(old), head + shown + suffix, kind
        yield "", "\n", "break"


def edition(n, literal):
    items = list(words(n))
    src = "".join(t[0] for t in items)
    ref = fold(literal)
    if src != ref:
        i = next((j for j, (a, b) in enumerate(zip(src, ref)) if a != b), min(len(src), len(ref)))
        raise ValueError((n, i, src[i : i + 28], ref[i : i + 28]))
    w = WIRES[n]
    header = (
        w["head"]
        .replace("To Chicherin, Moscow", "Чичерину, Москва")
        .replace(" via the plenipotentiary in Riga", " через полпреда в Риге")
        .replace("To Kopp, Berlin", "Коппу, Берлин")
        .replace("number absent", "без номера")
        .replace("No.", "№")
        .replace("April", "апреля")
        .replace("May", "мая")
        .replace("June", "июня")
        .replace("July", "июля")
        .replace("(sheet)", "(дата листа)")
    )
    end = (
        w["close"]
        .replace("Lutovinov", "Лутовинов")
        .replace("Kopp", "Копп")
        .replace("Chicherin", "Чичерин")
        .replace("July", "июля")
    )
    ru = " ".join(x[1] for x in items).strip().replace(" \n ", "\n\n")
    return f"⟨{header}⟩\n\n{ru}\n\n⟨{end}⟩\n", items


def audit(write=False):
    counts = {}
    for n, literal in decrypt(write).items():
        ru, items = edition(n, literal)
        project(f"texts/{n}/ru.txt", ru, write)
        assert read(f"texts/{n}/en.txt").strip()
        total = sum(kind in ("literal", "hole") for _, _, kind in items)
        holes = sum(kind == "hole" for _, _, kind in items)
        share = round(1 - holes / total, 6)
        counts[n] = {"cipher_words": total, "holes": holes, "read_share": share}
        print(f"{n}: {total - holes}/{total} words, {holes} holes")
    total = sum(r["cipher_words"] for r in counts.values())
    holes = sum(r["holes"] for r in counts.values())
    print(f"{total - holes}/{total} words, {holes} holes")
    if not write:
        outcome = json.loads(read("profile.json"))["outcome"]
        assert set(counts) == {t["doc"] for t in outcome["texts"]}
        for t in outcome["texts"]:
            c = counts[t["doc"]]
            assert all(t[k] == v for k, v in c.items())
            assert t["state"] == ("read" if c["read_share"] >= 0.95 else "read in part")
        assert outcome["fraction_read"] == round(1 - holes / total, 6)
        for line in read("SHA256SUMS.txt").splitlines():
            expected, name = line.split("  ", 1)
            assert digest(name) == expected, name
    return counts


# The shared comparer drops Cyrillic. Use two ASCII letters per Cyrillic
# letter, avoiding its u/v and i/j mergers. Keep one slot per unknown sign.
def transport(s):
    result = ""
    for c in fold(s):
        if c == "?":
            result += "#"
        else:
            i = ord(c) - ord("а")
            result += "ab"[i // 16] + "abcdefghklmnopqr"[i % 16]
    return result


def mechanical():
    return [
        (
            n,
            [
                [
                    (sign, transport(c) if c != "?" else None)
                    for _, _, sign, c in decode(n)
                    if c not in '."'
                ]
            ],
        )
        for n in WIRES
    ]


def reading():
    audit()
    # Compare against the literal division. Every editorial substitution
    # masks its exact source span. edition() checks the published wording.
    result = {}
    for n in WIRES:
        words_out = []
        for src, _, kind in words(n):
            if not src:
                continue
            letters = transport(src)
            words_out.append(letters if kind == "literal" else "[" + "#" * len(letters) + "]")
        result[n] = " ".join(words_out)
    return result


if __name__ == "__main__":
    audit("--write" in sys.argv)
