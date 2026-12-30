#!/usr/bin/env python3
"""Check of version 2 of Gyllenstierna's letter to the King (6 Nov 1710).
Decodes transcription.txt with ../key.tsv + key_additions.tsv, compares it with decryption.txt,
checks that word_ledger.tsv uses every cipher group once and in order, and counts the words.
Usage: python3 targets/stade1710/gyllenstierna_king_v2/check_v2.py [--write]"""
import pathlib
import re
import sys

D = pathlib.Path(__file__).resolve().parent
UML = str.maketrans("aou", "äöü")


def load_key():
    key = {}
    for line in (D.parent / "key.tsv").read_text(encoding="utf-8").splitlines():
        p = line.split("\t")
        if p[0].isdigit() and len(p) > 1:
            key[p[0]] = p[1].strip("⟨⟩")
    key["183"] = "1"  # key.tsv: en (1)
    for line in (D / "key_additions.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        code, value, _evidence, use = line.split("\t")
        if use != "hole":
            key[code] = value
    return key


def value(tok, key):
    v = key.get(tok.rstrip("u"))
    if v is None or v.startswith("?"):
        return f"<{tok}>"
    v = v.rstrip("?")
    return v.translate(UML) if tok.endswith("u") else v


key = load_key()
out, stream = [], []
for line in (D / "transcription.txt").read_text(encoding="utf-8").splitlines():
    if line.startswith("#"):
        continue
    label, rest = line.split(": ", 1)
    parts = []
    for p in re.split(r"(\[[^\]]*\])", rest):
        if p.startswith("["):
            parts.append(p)
        elif p.strip():
            stream += p.split()
            parts.append("·".join(value(t, key) for t in p.split()))
    out.append(f"{label}: " + " ".join(parts))
head = "# Output of the key on transcription.txt (key.tsv + key_additions.tsv), written by check_v2.py --write. <n> = no value.\n"
text = head + "\n".join(out) + "\n"
if "--write" in sys.argv:
    (D / "decryption.txt").write_text(text, encoding="utf-8")
assert text == (D / "decryption.txt").read_text(encoding="utf-8"), "decryption.txt differs"

rows = [r.split("\t") for r in (D / "word_ledger.tsv").read_text(encoding="utf-8").splitlines()[1:]]
assert [t for r in rows for t in r[2].split(".")] == stream, "the ledger does not cover the groups"
for r in rows:
    decoded = "".join(value(t, key) for t in r[2].split("."))
    assert decoded == r[3].replace("|", ""), r
    assert (r[4] == "hole") == bool(r[5]), r
    assert r[4] == "hole" or "<" not in r[3], r
read = sum(r[4] == "read" for r in rows)
print(f"[PASS] {len(stream)} groups; {read} of {len(rows)} cipher words ({read / len(rows):.1%}), {len(rows) - read} holes")
