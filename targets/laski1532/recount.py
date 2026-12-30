#!/usr/bin/env python3
"""Count the cipher words of laski1532 twice: by the image and key alone (count.py / words.tsv,
unchanged: 266 of 298 plain on the image, 286 of 298 with doubtful signs settled by sentence)
and with Łaski's own clear letter in the same file (clear_letter.txt, clear_words_2026-12-30.tsv).
Verify every mended word against clear_letter.txt in position and compare with profile.json.

Run from the repository root or this folder:
    python3 targets/laski1532/recount.py
    python3 targets/laski1532/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def norm_clear(s):
    # Expand parenthesized editorial expansions like Ill(ustrissi)me -> Illustrissime, join line breaks (impri\nmis -> imprimis, Tur\ncarum -> Turcarum)
    lines = [l.strip() for l in s.splitlines() if l.strip() and not l.startswith("#")]
    text = " ".join(lines)
    text = text.replace("impri mis", "imprimis").replace("Tur carum", "Turcarum").replace("pru denti", "prudenti")
    text = text.replace("(", "").replace(")", "")
    text = re.sub(r"[.,;:]+", " ", text)
    return " ".join(text.split()).lower()


def load_words():
    lines = [l for l in (HERE / "words.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    words = load_words()
    total = len(words)
    assert total == 298, total
    by_image = sum(1 for r in words if r["class"] == "image")
    by_context = sum(1 for r in words if r["class"] == "context")
    by_slip = sum(1 for r in words if r["class"] == "slip")
    assert (by_image, by_context, by_slip) == (266, 20, 12), (by_image, by_context, by_slip)
    non_image = {r["place"]: r for r in words if r["class"] != "image"}

    clear_text = norm_clear((HERE / "clear_letter.txt").read_text(encoding="utf-8"))
    cw_rows = load_clear_words()
    seen = set()
    for row in cw_rows:
        pl = row["place"]
        assert pl in non_image, f"{pl} is not a non-image hole"
        assert pl not in seen, f"duplicate place {pl}"
        seen.add(pl)
        wrow = non_image[pl]
        assert row["class"] == wrow["class"], (pl, row["class"], wrow["class"])
        assert row["key gives"] == wrow["key gives"], (pl, row["key gives"], wrow["key gives"])
        assert row["word"] == wrow["word"], (pl, row["word"], wrow["word"])
        assert row["source file"] == "clear_letter.txt"
        ctx = " ".join(row["context in clear copy"].split()).lower()
        assert ctx in clear_text, f"context not in clear_letter.txt: {ctx!r}"
        assert row["clear word"].lower() in ctx.split(), (row["clear word"], ctx)

    with_clear = by_image + len(seen)
    holes_left = total - with_clear
    assert (with_clear, holes_left) == (298, 0), (with_clear, holes_left)

    print(f"laski1532: from image alone {by_image}/{total} ({by_image/total:.3f}), "
          f"with doubtful signs settled by sentence {by_image+by_context}/{total} ({(by_image+by_context)/total:.3f}), "
          f"with Łaski's clear letter {with_clear}/{total} ({with_clear/total:.3f}), "
          f"holes left {holes_left} (297/{total} = {297/total:.3f} if f40r.L21.3 tractantur/tractatur stays open)")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    t = out["texts"][0]
    assert out["fraction_read"] == round(with_clear / total, 3), out["fraction_read"]
    assert (t["cipher_words"], t["holes"], t["read_share"]) == (total, holes_left, round(with_clear / total, 3)), t
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with clear_letter.txt")


if __name__ == "__main__":
    main()
