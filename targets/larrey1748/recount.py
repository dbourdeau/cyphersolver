#!/usr/bin/env python3
"""Count the cipher words of larrey1748 twice: by the code book alone (count.py, unchanged)
and with the contemporary office clear copy for 13 March 1749 (1749mar13_clear_copy.txt,
clear_words_2026-12-30.tsv). Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/larrey1748/recount.py
    python3 targets/larrey1748/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as cnt  # noqa: E402
from decode import LETTERS, key  # noqa: E402


def norm_space(s):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s.lower().replace("ij", "y")).split())


def load_tsv(name):
    lines = [l for l in (HERE / name).read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    k = key()
    sl = cnt.slips()
    slips_13 = {int(r["word_no"]): r for r in load_tsv("slips.tsv") if r["letter"] == "1749mar13"}

    cc_lines = [l for l in (HERE / "1749mar13_clear_copy.txt").read_text(encoding="utf-8").splitlines()
                if l.strip() and not l.startswith("#") and not l.startswith("[")]
    cc_text = " ".join(cc_lines).replace('="', "").replace("=", "")
    cc_norm = norm_space(cc_text)

    cw_rows = load_tsv("clear_words_2026-12-30.tsv")
    added_13 = set()
    for row in cw_rows:
        assert row["letter"] == "1749mar13", row
        wn = int(row["word_no"])
        assert wn in slips_13, f"word {wn} not in slips.tsv for 1749mar13"
        assert wn not in added_13, f"duplicate word {wn}"
        added_13.add(wn)
        sr = slips_13[wn]
        assert row["line"] == sr["line"], (row["line"], sr["line"])
        assert row["numbers"] == sr["numbers"], (row["numbers"], sr["numbers"])
        assert row["key output"] == sr["as_the_book_gives_them"], (row["key output"], sr["as_the_book_gives_them"])
        assert norm_space(row["clear word"]) == norm_space(sr["meant"]), (row["clear word"], sr["meant"])
        ctx = norm_space(row["context in clear copy"])
        assert norm_space(row["clear word"]) in ctx, (row["clear word"], ctx)
        assert ctx in cc_norm, f"context not found in 1749mar13_clear_copy.txt: {row['context in clear copy']!r}"

    # Verify the one remaining hole of 1749mar13 (word 21, Hertog van) really differs in clear copy ("Graaf van")
    assert 21 in slips_13 and 21 not in added_13
    assert "graaf van bedford" in cc_norm and "hertog van bedford" not in cc_norm

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    tot_w = tot_key = tot_both = 0
    for x in LETTERS:
        w = cnt.words(x)
        n = len(w)
        r_key = sum(cnt.read(word, gs, k) and (i not in sl.get(x, ())) for i, (word, gs) in enumerate(w, 1))
        r_both = r_key + (len(added_13) if x == "1749mar13" else 0)
        tot_w += n
        tot_key += r_key
        tot_both += r_both
        t = texts["larrey-" + x]
        assert t["cipher_words"] == n, (x, t["cipher_words"], n)
        assert t["holes"] == n - r_both, (x, t["holes"], n - r_both)
        assert t["read_share"] == round(r_both / n, 3), (x, t["read_share"], round(r_both / n, 3))
        if x == "1749mar13":
            print(f"1749mar13: by the key alone {r_key}/{n} ({r_key/n:.3f}), "
                  f"with 1749mar13_clear_copy.txt {r_both}/{n} ({r_both/n:.3f}), holes left {n - r_both}")

    print(f"all 28   : by the key alone {tot_key}/{tot_w} ({tot_key/tot_w:.3f}), "
          f"with 1749mar13 clear copy {tot_both}/{tot_w} ({tot_both/tot_w:.3f})")
    assert out["fraction_read"] == round(tot_both / tot_w, 3), out["fraction_read"]
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with 1749mar13_clear_copy.txt")


if __name__ == "__main__":
    main()
