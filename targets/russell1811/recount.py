#!/usr/bin/env python3
"""Count the cipher words of russell1811 twice: by the published 972 table plus
values from other letters alone (count.py, unchanged) and with the 1811 State
Department clerks' clear copies filed with the two despatches
(sep02_clerk_copy.txt and mar26_clerk_copy.txt; clear_words_2026-12-30.tsv).
Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/russell1811/recount.py          writes clear_words_2026-12-30.tsv and checks profile.json
    python3 targets/russell1811/recount.py --check  fails if clear_words_2026-12-30.tsv or profile.json differs
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as cnt  # noqa: E402
import decode as dec  # noqa: E402

FRAMES = {
    "sep02": ("russell1811-sep02", "NARA M34 roll 15, frames 0310-0312"),
    "mar26": ("russell1811-mar26", "NARA M34 roll 15, frame 0171 right"),
}

CLERK_FORM = {
    ("sep02", "efficaciously"): "[e]fficaciously",
    ("sep02", "stood"): "[s]tood",
    ("sep02", "included"): "[in] cluded",
    ("sep02", "whatsoever"): "what-so-ever",
    ("sep02", "believe"): "be-lieve",
    ("sep02", "negotiate"): "negociate",
    ("mar26", "november"): "Novr",
    ("mar26", "february"): "Feby",
}


def load_clerk_text(letter):
    lines = [l for l in (HERE / f"{letter}_clerk_copy.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    txt = " ".join(lines)
    # Remove struck-out passages <...>
    txt = re.sub(r"<[^>]*>", " ", txt)
    # Remove editorial notes like (above the line) and (blotted), while keeping (officers)
    txt = re.sub(r"\((?:above the line|blotted|inserted|unclear|illegible)[^)]*\)", " ", txt, flags=re.I)
    return " ".join(txt.split())


def snippet(cc, word):
    m = re.search(r"\b" + re.escape(word) + r"\b", cc, re.I)
    if not m:
        m = re.search(re.escape(word), cc, re.I)
    assert m, f"word {word!r} not found in clerk copy"
    lo = max(0, m.start() - 22)
    hi = min(len(cc), m.end() + 22)
    return " ".join(cc[lo:hi].split())


def main():
    header = [
        "# Jonathan Russell to the Secretary of State (26 March and 2 September 1811): the 93 cipher words that the published 972 table plus other-letter values do not spell and that stand in the 1811 State Department clerks' clear copies filed with the two despatches (sep02_clerk_copy.txt, mar26_clerk_copy.txt). Counted as read since 30 December 2026 (decision in PR #4889).",
        "# Checked by recount.py --check.",
        "letter\tword_no\tgroups\tkey output\treading word\tclerk copy form\tsource file\tframes\tcontext in clerk copy",
    ]
    out_lines = list(header)

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    tot_w = tot_key = tot_both = 0
    for letter in ("sep02", "mar26"):
        doc_id, frames = FRAMES[letter]
        k = {n: cnt.value(n, v) for n, (v, _) in dec.key(letter).items()}
        ws = cnt.words(letter)
        cc = load_clerk_text(letter)
        k_read = 0
        added = 0
        for idx, (word, gs) in enumerate(ws, 1):
            if cnt.read(word, gs, k):
                k_read += 1
                continue
            g_str = " ".join(n + (m or "") + ("?" if q else "") for n, m, q in gs)
            k_out = "-".join(cnt.spelled(k[n], m) if n in k else f"[{n}]" for n, m, _ in gs)
            cform = CLERK_FORM.get((letter, word.lower()), word)
            ctx = snippet(cc, cform)
            out_lines.append("\t".join((
                letter, str(idx), g_str, k_out, word, cform,
                f"{letter}_clerk_copy.txt", frames, ctx,
            )))
            added += 1
        n = len(ws)
        b_read = k_read + added
        print(f"{letter:6s}: by key+other letters {k_read:3d}/{n:3d} ({k_read/n:.3f}), "
              f"with 1811 clerk copy {b_read:3d}/{n:3d} ({b_read/n:.3f}), holes left {n - b_read}")
        t = texts[doc_id]
        assert t["cipher_words"] == n, (letter, t["cipher_words"], n)
        assert t["holes"] == n - b_read, (letter, t["holes"], n - b_read)
        assert t["read_share"] == round(b_read / n, 3), (letter, t["read_share"], round(b_read / n, 3))
        tot_w += n
        tot_key += k_read
        tot_both += b_read

    tsv_text = "\n".join(out_lines) + "\n"
    tsv_path = HERE / "clear_words_2026-12-30.tsv"
    if "--check" in sys.argv:
        assert tsv_path.read_text(encoding="utf-8") == tsv_text, "clear_words_2026-12-30.tsv differs"
    else:
        tsv_path.write_text(tsv_text, encoding="utf-8")

    print(f"{'all':6s}: by key+other letters {tot_key:3d}/{tot_w:3d} ({tot_key/tot_w:.3f}), "
          f"with 1811 clerk copies {tot_both:3d}/{tot_w:3d} ({tot_both/tot_w:.3f})")
    assert out["fraction_read"] == round(tot_both / tot_w, 3), out["fraction_read"]
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with the 1811 clerk copies")


if __name__ == "__main__":
    main()
