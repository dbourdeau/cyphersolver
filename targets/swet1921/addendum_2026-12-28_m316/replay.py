"""Key replay adapter for SWET addendum #12674 (NARA M316 roll 41 frame 0873)."""

import csv
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    "key": "../key.tsv and ../pool.tsv (order 034)",
    "transcription": "transcription_12674.txt",
    "reading": "division_12674.txt -> reading_12674.txt",
}


def digest(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r", b"")).hexdigest()


assert digest(PARENT / "key.tsv") == "7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423"

KEY = {
    r["pair"]: r["text"]
    for r in csv.DictReader((PARENT / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
}
ORDER_034 = next(
    [int(x) for x in r["order"].split()]
    for r in csv.DictReader((PARENT / "pool.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")
    if r["code"] == "034"
)


def decode_12674():
    lines = [
        ln.strip()
        for ln in (HERE / "transcription_12674.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    groups = " ".join(lines).split()
    opener, *body = groups
    assert opener == "42886" and len(body) == 196
    seq = []
    for i, field in enumerate(body):
        if i in (len(body) - 3, len(body) - 2):
            continue
        for d, c in enumerate(field, 1):
            if i >= 10 or d != 3:
                seq.append((c, f"{i + 1}.{d}"))
    seq = seq[:-4]  # fill=4
    n = len(seq)
    w = len(ORDER_034)
    row = [None] * n
    for pos, item in zip((i for col in ORDER_034 for i in range(col, n, w)), seq, strict=True):
        row[pos] = item
    return [(x, y, a + b, KEY.get(a + b, "?")) for (a, x), (b, y) in zip(row[::2], row[1::2], strict=True)]


def fold(text):
    return re.sub("[^а-я?]", "", text.lower().replace("ё", "е").replace("й", "и").replace("э", "е"))


def transport(s):
    result = ""
    for c in fold(s):
        if c == "?":
            result += "#"
        else:
            i = ord(c) - ord("а")
            result += "ab"[i // 16] + "abcdefghklmnopqr"[i % 16]
    return result


def words():
    for line in (HERE / "division_12674.txt").read_text(encoding="utf-8").splitlines():
        for token in line.split():
            split = re.split("([=~])", token, maxsplit=1)
            if len(split) == 1:
                assert "?" not in token, token
                yield fold(token), token, "literal"
            else:
                old, _, _ = split
                yield fold(old), token, "hole"


def mechanical():
    return [
        (
            "12674",
            [
                [
                    (sign, transport(c) if c != "?" else None)
                    for _, _, sign, c in decode_12674()
                    if c not in '."'
                ]
            ],
        )
    ]


def reading():
    tape = decode_12674()
    lit = "".join(t[3] for t in tape)
    items = list(words())
    assert "".join(t[0] for t in items) == fold(lit)
    out = []
    for src, _, kind in items:
        if not src:
            continue
        letters = transport(src)
        out.append(letters if kind == "literal" else "[" + "#" * len(letters) + "]")
    return {"12674": " ".join(out)}
