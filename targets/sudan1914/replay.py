"""Rebuild WINDSOR, check the print files, and replay every ink variant."""
import csv
import re
from itertools import product
from pathlib import Path
from string import ascii_lowercase

ROOT = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def rows(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def keyword_key(keyword, merge_ij=True):
    alphabet = ascii_lowercase.replace("j", "") if merge_ij else ascii_lowercase
    if merge_ij:
        keyword = keyword.replace("j", "i")
    mixed = "".join(dict.fromkeys(keyword + alphabet))
    return dict(zip(mixed, reversed(mixed)))


def project(key, text):
    return "".join(key.get(c, "?") if c.isalpha() else c for c in text)


def mechanical():
    key = keyword_key("windsor")
    cipher = (ROOT / "cipher.txt").read_text().split()
    # The full literal file retains the initial Z. The editorial layer
    # treats it as a possible boundary null and keeps it out of the prose.
    words = [[("Aglossa", None)], [("fistularia", None)]]
    letters = [(c, key[c]) for c in "".join(cipher)[1:]]
    return [("672", words + [letters[:7], letters[7:20], letters[20:]])]


def reading():
    text = (ROOT / "reading.md").read_text(encoding="utf-8")
    passages = re.findall(r"⟦([^⟧]+)⟧", text)
    return {"672": " ".join(passages).replace("[?", "[")}


def main():
    key = keyword_key("windsor")
    assert key == {r["cipher"]: r["plain"] for r in rows("key.tsv")}
    favored = (ROOT / "cipher.txt").read_text().strip()
    signs = "".join(favored.split())
    assert len(signs) == 25 and len(set(signs)) == 15
    plain = project(key, favored)
    assert "".join(plain.split()) == "zhowellsreexaminationstop"
    assert project(key, plain) == favored
    full = (ROOT / "transcription.txt").read_text()
    lines = favored.splitlines()
    decoded = full.replace("Aglossa", "[Aglossa]").replace("fistularia", "[fistularia]")
    for cipher_line in lines:
        decoded = decoded.replace(cipher_line, project(key, cipher_line).upper())
    assert decoded == (ROOT / "decryption.txt").read_text()
    ledger = rows("source/FEBRUARY-1914-LEDGER.tsv")
    assert "".join(r["ink_favored"] for r in ledger) == signs
    assert "".join(r["WINDSOR_IJ"] for r in ledger) == "".join(plain.split())
    assert "".join(r["WINDSOR_26"] for r in ledger) == project(keyword_key("windsor", False), signs)
    tapes = [signs[:8] + q + signs[9:11] + n + signs[12:] for n, q in product("nu", "qg")]
    assert tapes[0] == signs
    may_keys = [
        (row["date"], {a: b for pair in row["pairs"].split() for a, b in (pair, pair[::-1])})
        for row in rows("source/may-keys.tsv")
    ]
    projections = rows("source/failed-may.tsv")
    for tape, saved in zip(tapes, projections):
        assert saved["cipher"] == tape
        assert [project(pairs, tape) for _, pairs in may_keys] == [
            saved[date] for date, _ in may_keys
        ]
    validation = "".join(f"{c}\t{key[c]}\n" for c in signs)
    assert (ROOT / "validation.tsv").read_text() == validation
    for witness in rows("source/BOUNDARIES.tsv"):
        boundary_key = keyword_key(witness["keyword"].split()[0].lower())
        assert project(boundary_key, witness["literal_cipher"].replace("j", "i")) == witness["literal_projection"]
    ranks = rows("source/RANKED.tsv")
    for i, tape in enumerate(tapes, 1):
        top = [row for row in ranks if row["wire"] == f"target-{i}" and int(row["rank"]) <= 2]
        assert len(top) == 2
        assert {row["projection"] for row in top} == {
            project(key, tape), project(keyword_key("windsor", False), tape)
        }
    preferred_score = float(ranks[0]["score"])
    null = rows("source/NULL.tsv")
    assert len(null) == 199
    assert max(float(row["family_max"]) for row in null) < preferred_score
    for tape in tapes:
        print(tape, project(key, tape), project(keyword_key("windsor", False), tape))
        for date, pairs in may_keys:
            print(date, project(pairs, tape))
    print("Preferred worksheet:")
    print(favored.upper())
    print(plain.upper())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
