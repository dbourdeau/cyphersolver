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


def groups(n, witness="cipher"):
    return " ".join(
        s for s in read(f"texts/{n}/{witness}.txt").splitlines() if not s.startswith("#")
    ).split()


def unwrap(fields, w):
    """Preserve raw addresses. An inserted or replaced reading has an explicit label."""
    chunks = [(str(i), value) for i, value in enumerate(fields, 1)]
    # Edit addresses count the opener. The chunks above count only the body.
    edits = w.get("edits", "").split()
    for op in sorted(edits, key=lambda s: int(re.match(r".(\d+)", s)[1]), reverse=True):
        action, j, count, supplied = re.fullmatch(r"([DIR])(\d+)(?:\+(\d+))?(?:=(.*))?", op).groups()
        pos, count = int(j) - 1, int(count or 1)
        values = supplied.split(",") if supplied else ["?????"] * count
        edited = [(f"{action}{j}:{i}", v) for i, v in enumerate(values, 1)]
        if action == "D":
            del chunks[pos-1:pos-1+count]
        elif action == "I":
            chunks[pos:pos] = edited
        else:
            chunks[pos-1:pos] = edited
    payload = []
    for i, (g, field) in enumerate(chunks):
        assert re.fullmatch(r"[0-9?]{5}", field), (g, field)
        if i in (len(chunks)-3, len(chunks)-2):
            continue
        payload.append([(c, f"{g}.{d}") for d, c in enumerate(field, 1) if i >= 10 or d != 3])
    if "alignment" in w:
        it, payload = iter(payload), []
        for step in w["alignment"]:
            if step == "D":
                next(it)
            elif step == "M":
                payload.append(next(it))
            else:
                assert step == "I"
                payload.append([("?", "gap")] * (4 if len(payload) < 10 else 5))
        assert next(it, None) is None
    seq = [d for chunk in payload for d in chunk]
    for shift in reversed(w.get("shifts", "").split()):
        pos, delta = map(int, shift.split("/"))
        seq[pos:pos+max(0, delta)] = [("?", f"gap{pos}")] * max(0, -delta)
    return seq


def invert(seq, order, fill, limit=None):
    width = len(order)
    assert sorted(order) == list(range(width)) and 0 <= fill <= 4
    seq = seq[: len(seq) - fill]
    size = len(seq)
    assert size % 2 == 0
    row = [None] * size
    positions = (i for col in order for i in range(col, size, width))
    for pos, item in zip(positions, seq, strict=True):
        row[pos] = item
    for i, ((a, x), (b, y)) in enumerate(zip(row[::2], row[1::2], strict=True)):
        yield x, y, a + b, KEY.get(a + b, "?") if limit is None or i < limit else "?"


def decode(n, witness="cipher"):
    """Yield each dinome with both coordinates (body group.digit, starting at 1)."""
    w = WIRES[n]
    prefix = "B_" if witness == "B" else ""
    opener, *fields = groups(n, witness)
    assert (
        opener[0] in "02468"
        or (n in ("147", "240", "666") and opener == "?????")
        or (n == "177" and opener == "94602")
        or (n == "526" and opener == "?6084")
        or (n == "619" and opener == "76040")
        or (n == "322" and opener == "74026")
    ), (n, opener)
    if n == "654":
        assert fields[35:39] == ["34142", "82613"] * 2
        w = dict(w, edits="D39+2")
    if n == "538":
        assert fields[45:48] == ["11333", "?????", "16130"] and fields[60] == "1929035730"
        w = dict(w, edits="D48 R62=19290,35730")
    seq = unwrap(["?????" if x == "-" else x for x in fields], w)
    if n == "538":
        # Both halves of the ten-digit field are on the same physical group.
        for i, (v, address) in enumerate(seq):
            if address.startswith("R62:"):
                part, offset = map(int, address[4:].split("."))
                seq[i] = v, f"61.{5 * (part - 1) + offset}"
    return invert(seq, w[prefix + "order"], w[prefix + "fill"], w.get("limit"))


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
    assert (same, len(known), len(aligned) - len(known)) == (629, 655, 9)
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            cost = int(x != y and "?" not in (x, y))
            row.append(min(prev[j] + 1, row[-1] + 1, prev[j - 1] + cost))
        prev = row
    assert prev[-1] == len(extra_a) + len(extra_b) + len(known) - same == 36


def decrypt(write=False):
    validation = ["# model: ru-caw", "# source: unamended primary transcripts in wires.json order"]
    results = {}
    for n in WIRES:
        tape = list(decode(n))
        literal = "".join(t[3] for t in tape)
        assert len(tape) == int(WIRES[n]["test"]["pairs"]), n
        assert literal.count("?") == int(WIRES[n]["test"]["missing"]), n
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
            if proposal.startswith("«"):
                head, proposal = "«", proposal[1:]
            proposal = proposal.replace("_", " ")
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
        .replace("To Litvinov, Moscow", "Литвинову, Москва")
        .replace(" via the plenipotentiary in Riga", " через полпреда в Риге")
        .replace("To Kopp, Berlin", "Коппу, Берлин")
        .replace("number absent", "без номера")
        .replace("Berlin", "Берлин")
        .replace("Moscow", "Москва")
        .replace("Riga", "Рига")
        .replace("August", "августа")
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
        .replace("Brodowski", "Бродовский")
        .replace("Chicherin", "Чичерин")
        .replace("July", "июля")
    )
    ru = " ".join(x[1] for x in items).strip().replace(" \n ", "\n\n")
    return f"⟨{header}⟩\n\n{ru}\n" + (f"\n⟨{end}⟩\n" if end else ""), items


def supplements(write):
    """Parallel receptions and later image checks never enter the primary counts."""
    out = ["witness\tdoc\tpairs\tliteral"]
    for k, w in json.loads(read("copies.json")).items():
        fields = w["groups"].split()[1:]
        tape = list(invert(unwrap(fields, w), w["order"], w["fill"]))
        assert w["order"] == WIRES[w["doc"]]["order"]
        out.append("\t".join([k, w["doc"], " ".join(t[2] for t in tape), "".join(t[3] for t in tape)]))
    project("copies.tsv", "\n".join(out) + "\n", write)

    out = ["doc\tedits\tpair\tprimary\talternative\toutput"]
    for n, ops in (("327", "R16=44390 R18=00529 R25=43480"),
                   ("534", "R26=07183 R31=46218 R43=52224"),
                   ("354", "D37 D52"),
                   ("458", "R117=29457 R156=97450"),
                   ("590", "R26=47977 R42=34467 R43=99138 R52=30890 R81=10754"),
                   ("666", "I1=01135 I18=0393? R53=64196 R72=98639"),
                   ("592", "R12=21588 R25=43940 R45=28329 R48=73312 R52=05424 R53=00515 R73=31804 R86=48888 R92=23334 R96=43983 R102=73407 R103=12006 R104=73?90 R114=88121 R149=59086")):
        w = WIRES[n]
        fields = groups(n)[1:]
        alt_w = {"edits": ops}
        if "shifts" in w:
            alt_w["shifts"] = w["shifts"]
        alt = invert(unwrap(fields, alt_w), w["order"], w["fill"])
        for i, (a, b) in enumerate(zip(decode(n), alt, strict=True), 1):
            if a[2] != b[2]:
                out.append(f"{n}\t{ops}\t{i}\t{a[2]}\t{b[2]}\t{b[3]}")
    project("alternatives.tsv", "\n".join(out) + "\n", write)


def state(n, counts):
    if (counts["cipher_words"] - counts["holes"]) * 5 < counts["cipher_words"] * 3:
        # Maintainers' 60% rule (29 Dec 2026): under 60% literal words is "decoded, not read" and outside the total.
        return "decoded, not read"
    if n in ("621", "0437"):
        # 28 and 12 words, 2 holes each: the short-text floor is not claimed (see NOTES).
        return "read in part"
    if counts["read_share"] >= .95 or (counts["cipher_words"] < 40 and counts["holes"] <= 2):
        return "read"
    return "read in part"


def check_index(counts):
    index = list(csv.DictReader(read("catalogue.tsv").splitlines(), delimiter="\t"))
    assert len(index) == len(counts) == 127
    assert {r["doc"] for r in index} == set(counts)
    individual = set()
    for row in index:
        n = row["doc"]
        w, c = WIRES[n], counts[n]
        ids = [] if row["catalogue"] == "-" else list(map(int, row["catalogue"].split(", ")))
        assert ids == w["catalogue"]
        assert (669 in ids) == any(s.startswith("M316") for s in w["sources"])
        individual.update(set(ids) - {669})
        assert row["primary"] == w["witness"] and row["extent"] == w["extent"]
        assert row["order"].split()[0] == w["code"] and int(row["width"]) == len(w["order"])
        assert int(row["fill"]) == w["fill"] and row["state"] == state(n, c)
        assert (int(row["words"]), int(row["holes"])) == (c["cipher_words"], c["holes"])
        assert float(row["read_share"]) == c["read_share"]
    assert len(individual) == 77
    assert sum(r["extent"] == "continuous" for r in index) == 96


def audit(write=False):
    supplements(write)
    counts = {}
    for n, literal in decrypt(write).items():
        ru, items = edition(n, literal)
        project(f"texts/{n}/ru.txt", ru, write)
        en = read(f"texts/{n}/en.txt")
        assert en.strip() and en.count("[") == en.count("]"), n

        total = sum(kind in ("literal", "hole") for _, _, kind in items)
        holes = sum(kind == "hole" for _, _, kind in items)
        share = round(1 - holes / total, 6)
        counts[n] = {"cipher_words": total, "holes": holes, "read_share": share}
        print(f"{n}: {total - holes}/{total} words, {holes} holes")
    counted = [r for n, r in counts.items() if state(n, r) != "decoded, not read"]
    total = sum(r["cipher_words"] for r in counted)
    holes = sum(r["holes"] for r in counted)
    assert (len(counted), total - holes, total) == (110, 6293, 7618)
    print(f"{total - holes}/{total} words, {holes} holes")
    if not write:
        check_index(counts)
        outcome = json.loads(read("profile.json"))["outcome"]
        assert set(counts) == {t["doc"] for t in outcome["texts"]}
        for t in outcome["texts"]:
            c = counts[t["doc"]]
            assert all(t[k] == v for k, v in c.items())
            assert t["state"] == state(t["doc"], c)
            assert bool(t.get("floor_used")) == (t["state"] == "read" and c["read_share"] < .95)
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
