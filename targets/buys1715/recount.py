#!/usr/bin/env python3
"""Count the word numbers of buys1715 twice: by key.tsv alone (count.py, unchanged)
and with the States General secret-register clear copies of the six clear-copied Fagel
letters (clear_words_2026-12-30.tsv). Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/buys1715/recount.py          writes clear_words_2026-12-30.tsv and checks profile.json
    python3 targets/buys1715/recount.py --check  fails if clear_words_2026-12-30.tsv or profile.json differs
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as cnt  # noqa: E402
import decode as dec  # noqa: E402

REGISTER = {
    "1714-08-15": "1.01.02 inv. 11726, scans 156-157",
    "1714-08-24": "1.01.02 inv. 11726, scan 160",
    "1715-05-10-fagel": "1.01.02 inv. 11727, scans 293-295",
    "1715-08-26": "1.01.02 inv. 11727, scan 306",
    "1715-09-06": "1.01.02 inv. 11727, scan 310",
    "1717-05-28": "1.01.02 inv. 11729, scans 36-38",
}

# Exact orthography in the States General secret-register clear copy where it differs
# slightly from the code-book headword in corrections.tsv.
CLEAR_SPELLING = {
    ("1714-08-15", 33): "Groot Brittannien",
    ("1715-09-06", 13): "soude sijn",
    ("1715-09-06", 19): "souden mogen wesen",
    ("1715-09-06", 20): "prejuditie",
    ("1715-09-06", 26): "uit",
    ("1715-09-06", 45): "den Hertog van Orleans",
    ("1717-05-28", 103): "maaken",
    ("1717-05-28", 181): "sijne Czaarsche Majesteit",
    ("1717-05-28", 212): "spendeeren",
}


def norm(s):
    s = s.lower().replace("ij", "y").replace("é", "e").replace("è", "e")
    return " ".join(re.sub(r"[^a-z]+", " ", s).split())


def clear_text(doc):
    lines = [l for l in (HERE / f"{doc}_clear_copy.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines)


def snippet(cc, phrase):
    m = re.search(re.escape(phrase), cc, re.I)
    if not m:
        # Try ij/y flexible match
        pat = re.escape(phrase).replace("ij", "(?:ij|y)").replace("y", "(?:ij|y)")
        m = re.search(pat, cc, re.I)
    assert m, f"phrase {phrase!r} not found in clear copy"
    lo = max(0, m.start() - 20)
    hi = min(len(cc), m.end() + 20)
    return " ".join(cc[lo:hi].split())


def main():
    header = [
        "# Willem Buys and Paulus Scheltus to François Fagel (1714-1717): the 54 word numbers across the six clear-copied Fagel letters that key.tsv does not give as written and that stand in the States General secret-register clear copy of the same letter. Counted as read since 30 December 2026 (decision in PR #4889).",
        "# The two letters to Heinsius (10 May and 19 August 1715) have no clear copy and are not in this list. Checked by recount.py --check.",
        "doc\tn\tsheet\tclass\tbook word\tclear copy form\tsource file\tregister\tcontext in clear copy",
    ]
    out_lines = list(header)
    added = {}
    for doc in dec.DOCS:
        if doc not in REGISTER:
            continue
        cc = clear_text(doc)
        cc_n = norm(cc)
        added[doc] = 0
        for n, sheet, key_val, corr in cnt.rows(doc):
            if corr is None:
                continue
            phrase = CLEAR_SPELLING.get((doc, n), corr["word"])
            assert norm(phrase) in cc_n, (doc, n, phrase)
            ctx = snippet(cc, phrase)
            out_lines.append("\t".join((
                doc, str(n), sheet, corr["class"], corr["word"], phrase,
                f"{doc}_clear_copy.txt", REGISTER[doc], ctx,
            )))
            added[doc] += 1

    tsv_text = "\n".join(out_lines) + "\n"
    tsv_path = HERE / "clear_words_2026-12-30.tsv"
    if "--check" in sys.argv:
        assert tsv_path.read_text(encoding="utf-8") == tsv_text, "clear_words_2026-12-30.tsv differs"
    else:
        tsv_path.write_text(tsv_text, encoding="utf-8")

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    tot_w = tot_key = tot_both = 0
    for doc in dec.DOCS:
        R = cnt.rows(doc)
        n = len(R)
        k_read = sum(c is None for _, _, _, c in R)
        b_read = k_read + added.get(doc, 0)
        holes_left = n - b_read
        print(f"{doc:20s}: key {k_read:3d}/{n:3d} ({k_read/n:.3f}), with clear copy {b_read:3d}/{n:3d} ({b_read/n:.3f})")
        t = texts[doc]
        assert t["cipher_words"] == n, (doc, t["cipher_words"], n)
        assert t["holes"] == holes_left, (doc, t["holes"], holes_left)
        assert t["read_share"] == round(b_read / n, 3), (doc, t["read_share"], round(b_read / n, 3))
        if doc != "1715-08-19-heinsius":
            tot_w += n
            tot_key += k_read
            tot_both += b_read

    print(f"{'8 counted letters':20s}: key {tot_key:3d}/{tot_w:3d} ({tot_key/tot_w:.3f}), with clear copy {tot_both:3d}/{tot_w:3d} ({tot_both/tot_w:.3f})")
    assert out["fraction_read"] == round(tot_both / tot_w, 3), (out["fraction_read"], round(tot_both / tot_w, 3))
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with the secret-register clear copies")


if __name__ == "__main__":
    main()
