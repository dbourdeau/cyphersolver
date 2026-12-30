#!/usr/bin/env python3
"""Count the cipher words of nagasaki1874 twice: by key.tsv alone (replay.py, unchanged)
and with the contemporary interlinear kana glosses written beside the cipher pairs
(clear_words_2026-12-30.tsv). Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/nagasaki1874/recount.py
    python3 targets/nagasaki1874/recount.py --check
"""
import csv
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import replay as rep  # noqa: E402


def load_clear_words():
    lines = [l for l in (HERE / "clear_words_2026-12-30.tsv").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    key = rep.lookup(HERE / "key.tsv")
    primary = {}
    for label, page, groups, gloss, decoded, tokens in rep.records():
        if label == "saigo49_parallel":
            continue
        norm_gloss = rep.normalize_gloss(label, gloss)
        pos = 1
        word_map = {}
        for seg, kana, status in tokens:
            end = pos + len(seg) - 1
            rng = str(pos) if pos == end else f"{pos}–{end}"
            word_map[rng] = (seg, kana, status, "".join(key[g] for g in seg), norm_gloss[pos - 1:end])
            pos = end + 1
        primary[label] = (len(tokens), sum(s == "certain" for _, _, s in tokens), word_map, norm_gloss)

    cw_rows = load_clear_words()
    added = {k: 0 for k in primary}
    seen = set()
    for row in cw_rows:
        w = row["witness"]
        rng = row["groups"]
        assert (w, rng) not in seen, row
        seen.add((w, rng))
        assert w in primary, w
        _, _, word_map, norm_gloss = primary[w]
        assert rng in word_map, (w, rng)
        seg, kana, status, key_out, gloss_seg = word_map[rng]
        assert status == "held", (w, rng, status)
        assert " ".join(seg) == row["cipher pairs"], (seg, row["cipher pairs"])
        assert key_out == row["key output"], (key_out, row["key output"])
        assert gloss_seg == row["gloss reading"], (gloss_seg, row["gloss reading"])
        assert row["gloss context"] in norm_gloss, (row["gloss context"], norm_gloss)
        assert (HERE / row["source file"]).is_file(), row["source file"]
        added[w] += 1

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    tot_w = tot_key = tot_both = 0
    for label, (nw, nkey, _, _) in primary.items():
        nboth = nkey + added[label]
        holes_left = nw - nboth
        print(f"{label:18s}: by the key alone {nkey:2d}/{nw:2d} ({nkey/nw:.3f}), "
              f"with period glosses {nboth:2d}/{nw:2d} ({nboth/nw:.3f})")
        t = texts[label]
        assert t["cipher_words"] == nw, (label, t["cipher_words"], nw)
        assert t["holes"] == holes_left, (label, t["holes"], holes_left)
        assert abs(t["read_share"] - nboth / nw) < 1e-6, (label, t["read_share"], nboth / nw)
        tot_w += nw
        tot_key += nkey
        tot_both += nboth

    print(f"{'primary_total':18s}: by the key alone {tot_key:2d}/{tot_w:2d} ({tot_key/tot_w:.3f}), "
          f"with period glosses {tot_both:2d}/{tot_w:2d} ({tot_both/tot_w:.3f})")
    assert abs(out["fraction_read"] - tot_both / tot_w) < 1e-6, out["fraction_read"]
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with the period glosses")


if __name__ == "__main__":
    main()
