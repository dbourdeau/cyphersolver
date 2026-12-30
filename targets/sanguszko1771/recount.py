#!/usr/bin/env python3
"""Count the cipher words of sanguszko1771 twice: by key/key_v2.json alone
(reading/READING_table.tsv, scripts/reading_count.py, unchanged) and with the
unambiguous words of the contemporary interlinear decipherment written above the
cipher lines (transcription/gloss_v2.txt, clear_words_2026-12-30.tsv).
Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/sanguszko1771/recount.py
    python3 targets/sanguszko1771/recount.py --check
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_tsv(path):
    lines = [l for l in path.read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def load_glosses():
    out = {}
    for l in (HERE / "transcription/gloss_v2.txt").read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#") and ":" in l:
            k, v = l.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def main():
    table = load_tsv(HERE / "reading/READING_table.tsv")
    glosses = load_glosses()
    cw_rows = load_tsv(HERE / "clear_words_2026-12-30.tsv")

    total = len(table)
    key_sure = sum(r["label"] == "sure" for r in table)
    holes = {i: r for i, r in enumerate(table, 1) if r["label"] == "hole"}
    assert total == 104 and key_sure == 98 and len(holes) == 6, (total, key_sure, len(holes))

    seen = set()
    for row in cw_rows:
        wn = int(row["word_no"])
        assert wn in holes, f"word_no {wn} is not a hole in READING_table.tsv"
        assert wn not in seen, f"duplicate word_no {wn}"
        seen.add(wn)
        tr = holes[wn]
        assert tr["line"] == row["line"], (tr["line"], row["line"])
        assert tr["word"] == row["reading word"], (tr["word"], row["reading word"])
        gl = glosses[row["gloss line"]]
        assert row["gloss word"] in row["context in interlinear gloss"]
        assert row["context in interlinear gloss"] in gl, (row["context in interlinear gloss"], gl)

    with_gloss = key_sure + len(seen)
    holes_left = total - with_gloss
    print(f"sanguszko1771 (R7523): by key v2 alone {key_sure}/{total} ({key_sure/total:.3f}), "
          f"with interlinear gloss {with_gloss}/{total} ({with_gloss/total:.3f}), holes left {holes_left}")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    t = out["texts"][0]
    assert out["fraction_read"] == round(with_gloss / total, 3), out["fraction_read"]
    assert (t["cipher_words"], t["holes"], t["read_share"]) == (total, holes_left, round(with_gloss / total, 3)), t
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with transcription/gloss_v2.txt")


if __name__ == "__main__":
    main()
