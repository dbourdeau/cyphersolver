#!/usr/bin/env python3
"""Count the cipher words of dieguez1914 twice: by the key alone (words_CMXV.35.3433.1-2.tsv,
from scripts/decrypt.py, unchanged) and with the contemporary clear copy filed beside the
telegram (transcription/clearcopy_CMXV.35.3433.2-2.txt, clear_words_2026-12-30.tsv).
Verify every mended word against the clear copy in position and compare with profile.json.

Run from the repository root or this folder:
    python3 targets/dieguez1914/recount.py
    python3 targets/dieguez1914/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def norm_text(s):
    # Join line-break hyphens (e.g. contra-|revolución -> contrarevolución), drop [image 2] marker, normalize whitespace/punct.
    s = re.sub(r"\[image \d+\]", " ", s)
    s = re.sub(r"-\s*\|\s*", "", s)
    s = s.replace("|", " ")
    s = re.sub(r"[\"'.,;:()\[\]]+", " ", s)
    return " ".join(s.split()).lower()


def load_words():
    lines = [l for l in (HERE / "words_CMXV.35.3433.1-2.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    return [r for r in rows if r["count"] != "not a word"]


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_clear_copy():
    lines = [l.strip() for l in (HERE / "transcription/clearcopy_CMXV.35.3433.2-2.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return norm_text(" ".join(lines))


def main():
    words = load_words()
    total = len(words)
    assert total == 33, total
    key_read = sum(1 for r in words if r["count"].startswith("read"))
    holes = {idx: r for idx, r in enumerate(words, 1) if r["count"] == "hole"}
    assert key_read == 19 and len(holes) == 14, (key_read, len(holes))

    clear_text = load_clear_copy()
    cw_rows = load_clear_words()
    seen = set()
    for row in cw_rows:
        idx = int(row["word"])
        assert idx in holes, f"word {idx} is not a key-alone hole"
        assert idx not in seen, f"duplicate word {idx}"
        seen.add(idx)
        wrow = holes[idx]
        assert row["groups"] == wrow["groups"], (idx, row["groups"], wrow["groups"])
        assert row["key output"] == wrow["key_output"], (idx, row["key output"], wrow["key_output"])
        assert row["clear word"] == wrow["copy_word"], (idx, row["clear word"], wrow["copy_word"])
        assert row["source file"] == "transcription/clearcopy_CMXV.35.3433.2-2.txt"
        ctx = norm_text(row["context in clear copy"])
        assert ctx in clear_text, f"context not in clear copy: {ctx!r}"
        assert norm_text(row["clear word"]) in ctx.split(), (row["clear word"], ctx)

    # Confirm the two kept-open holes are excluded
    open_ids = sorted(set(holes) - seen)
    assert open_ids == [3, 19], open_ids

    with_clear = key_read + len(seen)
    holes_left = total - with_clear
    print(f"dieguez1914: by the key alone {key_read}/{total} ({key_read/total:.3f}), "
          f"with clear copy CMXV.35.3433.2-2 {with_clear}/{total} ({with_clear/total:.3f}), "
          f"holes left {holes_left} (words {open_ids}: fraguado/Irapuato, denuncian; "
          f"{with_clear-1}/{total} = {(with_clear-1)/total:.3f} if word 10 y/fu is kept open)")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    t = out["texts"][0]
    assert out["fraction_read"] == round(with_clear / total, 3), out["fraction_read"]
    assert (t["cipher_words"], t["holes"], t["read_share"]) == (total, holes_left, round(with_clear / total, 3)), t
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with transcription/clearcopy_CMXV.35.3433.2-2.txt")


if __name__ == "__main__":
    main()
