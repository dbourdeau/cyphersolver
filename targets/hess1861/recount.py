#!/usr/bin/env python3
"""Count the cipher words of hess1861 twice: by the key alone (scripts/decode.py, unchanged)
and with Hess's own enclosed clear solution (solution_hess1861.txt, clear_words_2026-12-30.tsv).
Verify every mended word against the clear copy in position and compare with profile.json.

Run from the repository root or this folder:
    python3 targets/hess1861/recount.py
    python3 targets/hess1861/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "scripts"))
import decode as dec  # noqa: E402


def norm(s):
    return re.sub(r"[^a-z]", "", s.lower())


def load_solution_words():
    lines = [l.strip() for l in (HERE / "solution_hess1861.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return re.findall(r"[A-Za-z]+", " ".join(lines))


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    music_rows = [r for r in dec.rows("music_hess1861.tsv") if r["word"] != "-"]
    sol_words = load_solution_words()
    assert len(music_rows) == len(sol_words) == 18, (len(music_rows), len(sol_words))

    key_exact = 0
    holes = {}
    for idx, (r, sw) in enumerate(zip(music_rows, sol_words), 1):
        s = dec.signs(r["notes"])
        out = "".join(dec.KEY[x] for x in s)
        assert norm(r["word"]) == norm(sw), (idx, r["word"], sw)
        if out == norm(r["word"]):
            key_exact += 1
        else:
            holes[idx] = (r["bar"], " ".join(s), out, sw)

    cw_rows = load_clear_words()
    seen = set()
    for row in cw_rows:
        idx = int(row["word"])
        assert idx in holes, f"word {idx} is not a key-alone hole"
        assert idx not in seen, f"duplicate word {idx}"
        seen.add(idx)
        bar, notes_s, key_out, sw = holes[idx]
        assert row["bar"] == bar, (row["bar"], bar)
        assert row["notes"] == notes_s, (row["notes"], notes_s)
        assert row["key output"] == key_out, (row["key output"], key_out)
        assert row["clear word"] == sw, (row["clear word"], sw)
        assert row["source file"] == "solution_hess1861.txt"
        # Check exact surrounding words in solution_hess1861.txt
        lo = max(0, idx - 3)
        hi = min(len(sol_words), idx + 2)
        window = " ".join(sol_words[lo:hi]).lower()
        ctx = " ".join(re.findall(r"[A-Za-z]+", row["context in clear copy"])).lower()
        assert ctx in window, (ctx, window)

    total = len(music_rows)
    with_clear = key_exact + len(seen)
    holes_left = total - with_clear
    print(f"hess1861: by the key alone {key_exact}/{total} ({key_exact/total:.3f}), "
          f"with Hess's enclosed solution {with_clear}/{total} ({with_clear/total:.3f}), "
          f"holes left {holes_left}")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    t = out["texts"][0]
    assert out["fraction_read"] == round(with_clear / total, 3), out["fraction_read"]
    assert (t["cipher_words"], t["holes"], t["read_share"]) == (total, holes_left, round(with_clear / total, 3)), t
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with solution_hess1861.txt")


if __name__ == "__main__":
    main()
