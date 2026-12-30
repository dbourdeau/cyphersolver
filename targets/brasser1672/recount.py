#!/usr/bin/env python3
"""Count the cipher words of brasser1672 twice: by the key alone (count_words.py / COUNTS.json,
unchanged) and with the States General clerk's decipherment of the 3 July 1672 report
(parallel/decipherment_1672.txt, clear_words_2026-12-30.tsv). Verify every mended word in
position and compare with profile.json.

Run from the repository root or this folder:
    python3 targets/brasser1672/recount.py
    python3 targets/brasser1672/recount.py --check
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_clear_copy():
    lines = [l.strip() for l in (HERE / "parallel/decipherment_1672.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines).lower()


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    counts = json.loads((HERE / "COUNTS.json").read_text(encoding="utf-8"))
    dewitt_holes = list(counts["dewitt"]["hole_words"])
    assert len(dewitt_holes) == 15, len(dewitt_holes)

    clear_text = load_clear_copy()
    cw_rows = load_clear_words()
    mended_tokens = set()
    for row in cw_rows:
        assert row["doc"] == "dewitt", row
        tok = row["reading token"]
        assert tok in dewitt_holes, f"{tok} not in dewitt hole_words"
        assert tok not in mended_tokens, f"duplicate token {tok}"
        mended_tokens.add(tok)
        assert row["source file"] == "parallel/decipherment_1672.txt"
        ctx = " ".join(row["context in clear copy"].split()).lower()
        assert ctx in clear_text, f"context not in parallel/decipherment_1672.txt: {ctx!r}"
        assert row["clear word"].lower() in ctx.split(), (row["clear word"], ctx)

    open_tokens = [h for h in dewitt_holes if h not in mended_tokens]
    assert open_tokens == ["[?simpelijck]"], open_tokens

    # Per-letter and pooled counts
    key_tot_read = sum(v["read"] for v in counts.values())
    key_tot_words = sum(v["cipher_words"] for v in counts.values())
    assert (key_tot_read, key_tot_words) == (254, 294), (key_tot_read, key_tot_words)

    dewitt_new_read = counts["dewitt"]["read"] + len(mended_tokens)
    dewitt_new_holes = counts["dewitt"]["cipher_words"] - dewitt_new_read
    assert (dewitt_new_read, dewitt_new_holes) == (197, 1)

    new_tot_read = key_tot_read + len(mended_tokens)
    assert new_tot_read == 268

    print(f"brasser1672 dewitt: by the key alone {counts['dewitt']['read']}/198 ({counts['dewitt']['read']/198:.3f}), "
          f"with States General decipherment {dewitt_new_read}/198 ({dewitt_new_read/198:.3f}), "
          f"holes left {dewitt_new_holes} ({open_tokens[0]}: States General copy has 'simpel')")
    print(f"brasser1672 pooled (4 letters): by the key alone {key_tot_read}/{key_tot_words} ({key_tot_read/key_tot_words:.3f}), "
          f"with dewitt recounted {new_tot_read}/{key_tot_words} ({new_tot_read/key_tot_words:.3f})")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    assert out["fraction_read"] == round(new_tot_read / key_tot_words, 3), out["fraction_read"]
    by_doc = {t["doc"]: t for t in out["texts"]}
    assert (by_doc["dewitt"]["cipher_words"], by_doc["dewitt"]["holes"], by_doc["dewitt"]["read_share"]) == (198, 1, 0.995)
    assert (by_doc["may1672"]["cipher_words"], by_doc["may1672"]["holes"], by_doc["may1672"]["read_share"]) == (40, 12, 0.7)
    assert (by_doc["june1672"]["cipher_words"], by_doc["june1672"]["holes"], by_doc["june1672"]["read_share"]) == (39, 11, 0.718)
    assert (by_doc["feb1672dup"]["cipher_words"], by_doc["feb1672dup"]["holes"], by_doc["feb1672dup"]["read_share"]) == (17, 2, 0.882)
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with parallel/decipherment_1672.txt")


if __name__ == "__main__":
    main()
