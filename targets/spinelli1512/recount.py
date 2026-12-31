#!/usr/bin/env python3
"""Count the cipher words of spinelli1512 twice: by key_v2.tsv alone
(reading_words.tsv, unchanged) and with the unambiguous contemporary interlinear
glosses recorded in glosses.md and the blind 2 Dec 2026 gloss check in NOTES.md
(clear_words_2026-12-30.tsv). Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/spinelli1512/recount.py
    python3 targets/spinelli1512/recount.py --check
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent

DOC_FOR = {"A": "C_CRAR-0055", "B": "C_CRAR-0056"}


def load_words():
    out = []
    for l in (HERE / "reading_words.tsv").read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        p = l.split("\t")
        out.append({"letter": p[0], "lines": p[1], "word": p[2], "status": p[3], "note": p[4] if len(p) > 4 else ""})
    return out


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    ws = load_words()
    gloss_txt = (HERE / "glosses.md").read_text(encoding="utf-8")
    notes_txt = (HERE / "NOTES.md").read_text(encoding="utf-8")
    sources = {"glosses.md": gloss_txt, "NOTES.md": notes_txt}

    # Index non-R words by (letter, lines, word)
    non_r = {}
    totals = {"A": 0, "B": 0}
    key_r = {"A": 0, "B": 0}
    for w in ws:
        let = w["letter"]
        totals[let] += 1
        if w["status"] == "R":
            key_r[let] += 1
        else:
            k = (let, w["lines"], w["word"])
            assert k not in non_r, f"duplicate non-R key {k}"
            non_r[k] = w["status"]

    cw_rows = load_clear_words()
    added = {"A": 0, "B": 0}
    seen = set()
    for row in cw_rows:
        k = (row["letter"], row["lines"], row["word"])
        assert k in non_r, f"not a non-R word in reading_words.tsv: {k}"
        assert k not in seen, f"duplicate clear word: {k}"
        seen.add(k)
        assert non_r[k] == row["key_status"], (k, non_r[k], row["key_status"])
        src_txt = sources[row["source file"]]
        assert row["gloss form"] in row["context in interlinear gloss"], row
        assert row["context in interlinear gloss"] in src_txt, (
            f"context {row['context in interlinear gloss']!r} not found in {row['source file']}"
        )
        added[row["letter"]] += 1

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    tot_w = tot_key = tot_both = 0
    for let in ("A", "B"):
        n = totals[let]
        kr = key_r[let]
        br = kr + added[let]
        holes_left = n - br
        print(f"Letter {let} ({DOC_FOR[let]}): by key v2 alone {kr:2d}/{n:2d} ({kr/n:.3f}), "
              f"with interlinear glosses {br:2d}/{n:2d} ({br/n:.3f}), holes left {holes_left}")
        t = texts[DOC_FOR[let]]
        assert t["cipher_words"] == n, (let, t["cipher_words"], n)
        assert t["holes"] == holes_left, (let, t["holes"], holes_left)
        assert t["read_share"] == round(br / n, 3), (let, t["read_share"], round(br / n, 3))
        tot_w += n
        tot_key += kr
        tot_both += br

    print(f"Both letters       : by key v2 alone {tot_key:3d}/{tot_w:3d} ({tot_key/tot_w:.3f}), "
          f"with interlinear glosses {tot_both:3d}/{tot_w:3d} ({tot_both/tot_w:.3f}), holes left {tot_w - tot_both}")
    assert out["fraction_read"] == round(tot_both / tot_w, 3), out["fraction_read"]
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with glosses.md and NOTES.md")


if __name__ == "__main__":
    main()
