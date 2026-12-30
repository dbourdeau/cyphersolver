#!/usr/bin/env python3
"""Mechanical decoder and checker for vatlat3102 (Vat. lat. 3102, ff. 28r-28v).

Usage:
    python3 decode.py           # write decryption.txt and validation.tsv
    python3 decode.py --check   # verify key.tsv, transcription.txt, words.tsv, decryption.txt, validation.tsv
"""
import collections
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOC = "f28r-28v"


def load_key():
    key = {}
    counts_col = {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        sign, plain = parts[0].strip(), parts[1].strip()
        key[sign] = plain
        counts_col[sign] = int(parts[3].strip())
    return key, counts_col


def load_transcription():
    rows = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        rows.append({
            "id": parts[0].strip(),
            "folio_line": parts[1].strip(),
            "context": parts[2].strip(),
            "signs": parts[3].strip().split(),
            "notes": parts[4].strip() if len(parts) > 4 else "",
        })
    return rows


def load_words():
    rows = []
    for line in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        rows.append({
            "id": parts[0].strip(),
            "folio_line": parts[1].strip(),
            "signs": parts[2].strip().split(),
            "key_output": parts[3].strip(),
            "reading": parts[4].strip(),
            "status": parts[5].strip(),
            "note": parts[6].strip() if len(parts) > 6 else "",
        })
    return rows


def decode_word(signs, key):
    return "".join(key.get(s, "?") for s in signs)


def build_decryption(trans, key):
    lines = [
        "# Mechanical decryption of Vat. lat. 3102, ff. 28r-28v (uncorrected key.tsv output)",
        "# id\tfolio_line\tkey_output\tsigns",
    ]
    for r in trans:
        out = decode_word(r["signs"], key)
        lines.append(f"{r['id']}\t{r['folio_line']}\t{out}\t{' '.join(r['signs'])}")
    return "\n".join(lines) + "\n"


def build_validation(trans, words, key):
    by_id = {w["id"]: w for w in words}
    lines = [
        "# model: la-letters",
        "# source: transcription.txt with key.tsv; only the 35 exact straight-read words scored (8 hole words masked as ?)",
    ]
    for r in trans:
        w = by_id[r["id"]]
        is_exact = (w["status"] == "exact")
        for s in r["signs"]:
            if is_exact and s in key:
                lines.append(f"{s}\t{key[s]}")
            else:
                lines.append(f"{s}\t?")
        lines.append("gap\t?")
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv[1:]
    key, key_counts = load_key()
    trans = load_transcription()
    words = load_words()

    dec_text = build_decryption(trans, key)
    val_text = build_validation(trans, words, key)

    if not check:
        with (HERE / "decryption.txt").open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(dec_text)
        with (HERE / "validation.tsv").open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(val_text)

    # Verify consistency
    assert len(trans) == len(words), f"row count mismatch: {len(trans)} vs {len(words)}"
    sign_counts = collections.Counter()
    exact_words = 0
    hole_words = 0
    exact_signs = 0
    total_signs = 0
    for r, w in zip(trans, words):
        assert r["id"] == w["id"], f"id mismatch: {r['id']} vs {w['id']}"
        assert r["signs"] == w["signs"], f"signs mismatch on {r['id']}"
        got = decode_word(r["signs"], key)
        assert got == w["key_output"], f"key_output mismatch on {r['id']}: {got} vs {w['key_output']}"
        for s in r["signs"]:
            total_signs += 1
            if s != "?":
                sign_counts[s] += 1
                assert s in key, f"unmapped sign {s!r} in {r['id']}"
        if w["status"] == "exact":
            exact_words += 1
            exact_signs += len(r["signs"])
        else:
            hole_words += 1

    # Check key.tsv counts match transcription
    for s, c in key_counts.items():
        if sign_counts[s] != c:
            raise AssertionError(f"key.tsv count mismatch for {s!r}: key.tsv={c}, actual={sign_counts[s]}")
    assert set(sign_counts.keys()) == set(key.keys()), "sign inventory mismatch"

    if check:
        got_dec = (HERE / "decryption.txt").read_text(encoding="utf-8")
        got_val = (HERE / "validation.tsv").read_text(encoding="utf-8")
        assert got_dec == dec_text, "decryption.txt out of date"
        assert got_val == val_text, "validation.tsv out of date"

    print(
        f"vatlat3102 OK: {exact_words}/{len(words)} cipher words exact ({exact_words/len(words)*100:.1f}%), "
        f"{hole_words} holes; {total_signs} cipher signs ({len(key)} distinct mapped + 1 unresolved '?'); "
        f"{exact_signs} signs in exact words"
    )


if __name__ == "__main__":
    main()
