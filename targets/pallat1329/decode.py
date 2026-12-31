#!/usr/bin/env python3
"""Mechanical decoder and checker for pallat1329 (Pal. lat. 1329, f. 19v).

Each enciphered word is written right-to-left (reversed) on the manuscript; decoding
reverses each word's sign sequence and applies the monoalphabetic key in key.tsv.

Usage:
    python3 decode.py           # write decryption.txt and validation.tsv
    python3 decode.py --check   # verify key.tsv, transcription.txt, words.tsv, decryption.txt, validation.tsv
"""
import collections
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOC = "f19v"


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
            "line": parts[1].strip(),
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
            "line": parts[1].strip(),
            "signs": parts[2].strip().split(),
            "reversed_signs": parts[3].strip().split(),
            "key_output": parts[4].strip(),
            "reading": parts[5].strip(),
            "status": parts[6].strip(),
            "note": parts[7].strip() if len(parts) > 7 else "",
        })
    return rows


def decode_word(signs, key):
    return "".join(key.get(s, "?") for s in reversed(signs))


def build_decryption(trans, key):
    lines = [
        "# Mechanical decryption of Pal. lat. 1329, f. 19v (word-reversed key.tsv output)",
        "# id\tline\tkey_output\tsigns_as_written\treversed_signs",
    ]
    for r in trans:
        rev = list(reversed(r["signs"]))
        out = "".join(key.get(s, "?") for s in rev)
        lines.append(f"{r['id']}\t{r['line']}\t{out}\t{' '.join(r['signs'])}\t{' '.join(rev)}")
    return "\n".join(lines) + "\n"


def build_validation(trans, words, key):
    by_id = {w["id"]: w for w in words}
    lines = [
        "# model: la-letters",
        "# source: transcription.txt (each word reversed right-to-left) with key.tsv; 6 exact straight-read words (47 tokens; short text)",
    ]
    for r in trans:
        w = by_id[r["id"]]
        is_exact = (w["status"] == "exact")
        for s in reversed(r["signs"]):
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

    assert len(trans) == len(words), f"row count mismatch: {len(trans)} vs {len(words)}"
    sign_counts = collections.Counter()
    exact_words = 0
    hole_words = 0
    exact_signs = 0
    total_signs = 0
    for r, w in zip(trans, words):
        assert r["id"] == w["id"]
        assert r["signs"] == w["signs"]
        assert list(reversed(r["signs"])) == w["reversed_signs"]
        got = decode_word(r["signs"], key)
        assert got == w["key_output"], f"key_output mismatch on {r['id']}: {got} vs {w['key_output']}"
        for s in r["signs"]:
            total_signs += 1
            if s != "?":
                sign_counts[s] += 1
                assert s in key, f"unmapped sign {s!r}"
        if w["status"] == "exact":
            exact_words += 1
            exact_signs += len(r["signs"])
        else:
            hole_words += 1

    for s, c in key_counts.items():
        assert sign_counts[s] == c, f"key.tsv count mismatch for {s!r}: key.tsv={c}, actual={sign_counts[s]}"
    assert set(sign_counts.keys()) == set(key.keys()), "sign inventory mismatch"

    if check:
        assert (HERE / "decryption.txt").read_text(encoding="utf-8") == dec_text, "decryption.txt out of date"
        assert (HERE / "validation.tsv").read_text(encoding="utf-8") == val_text, "validation.tsv out of date"

    print(
        f"pallat1329 OK: {exact_words}/{len(words)} cipher words exact ({exact_words/len(words)*100:.1f}%), "
        f"{hole_words} holes; {total_signs} cipher signs ({len(key)} distinct tokens); "
        f"{exact_signs} signs in exact words"
    )


if __name__ == "__main__":
    main()
