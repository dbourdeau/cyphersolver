#!/usr/bin/env python3
"""Count the cipher words of pavia1548 twice: by the key alone (texts/*/words.tsv,
primary values of key.tsv, unchanged) and with the six contemporary Florentine chancery
decipherment slips on disk (texts/{263,643,136,160,502,505}/slip.txt, listed in
clear_words_2026-12-30.tsv). Verify every counted word in its context on disk and
compare both counts against profile.json.

Run from the repository root or this folder:
    python3 targets/pavia1548/recount.py
    python3 targets/pavia1548/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DOCS = ("287", "263", "643", "136", "160", "502", "505")


def read_tsv(path):
    lines = [
        line
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    return list(csv.DictReader(lines, delimiter="\t"))


def parse_source_line(src):
    path_str, line_spec = src.rsplit(":", 1)
    if "-" in line_spec:
        a, b = line_spec.split("-", 1)
        return path_str, int(a), int(b)
    n = int(line_spec)
    return path_str, n, n


def check_clear_word_in_context(clear_word, context):
    s = context.replace("\u2019", "'").lower()
    w = clear_word.replace("\u2019", "'").strip().lower()
    s_joined = re.sub(r"-\s*/\s*[rv]\d+\s+", "", s)
    w_clean = re.sub(r"[,.?:;]+$", "", w)
    if w in s or w_clean in s or w in s_joined or w_clean in s_joined:
        return True
    s_noparen = re.sub(r"[()]", "", s_joined)
    w_noparen = re.sub(r"[()]", "", w_clean)
    if w_noparen in s_noparen:
        return True
    parts = [p for p in w_clean.split() if p]
    return bool(parts) and all(p in s_joined for p in parts)


def load_key_alone():
    doc_totals = {}
    doc_key_read = {}
    holes = {}
    for doc in DOCS:
        words_rows = read_tsv(HERE / "texts" / doc / "words.tsv")
        rd_text = (HERE / "texts" / doc / "reading_it.txt").read_text(encoding="utf-8")
        rd_tokens = "\n".join(re.findall(r"⟦(.*?)⟧", rd_text, flags=re.S)).split()
        assert len(words_rows) == len(rd_tokens), (doc, len(words_rows), len(rd_tokens))
        doc_totals[doc] = len(words_rows)
        doc_key_read[doc] = sum(1 for r in words_rows if r["class"] == "exact")
        for r, tok in zip(words_rows, rd_tokens):
            if r["class"] != "exact":
                holes[f"{doc}:{r['word']}"] = tok
    return doc_totals, doc_key_read, holes


def main():
    doc_totals, doc_key_read, holes = load_key_alone()
    total = sum(doc_totals.values())
    key_read = sum(doc_key_read.values())
    assert total == 1602 and key_read == 1238 and len(holes) == 364, (total, key_read, len(holes))

    cw_rows = read_tsv(HERE / "clear_words_2026-12-30.tsv")
    seen = set()
    added_by_doc = {d: 0 for d in DOCS}
    open_by_doc = {d: 0 for d in DOCS}
    file_cache = {}

    for row in cw_rows:
        place = row["place"]
        assert place in holes, f"place {place} is not a key-alone hole"
        assert place not in seen, f"duplicate place {place}"
        seen.add(place)
        assert row["cipher_word"] == holes[place], (place, row["cipher_word"], holes[place])
        doc = place.split(":", 1)[0]
        decision = row["decision"]
        assert decision in ("counted", "open"), (place, decision)

        src = row["source_line"]
        ctx = row["context"]
        if src != "-":
            rel_path, l1, l2 = parse_source_line(src)
            assert not rel_path.startswith("/") and ".." not in pathlib.Path(rel_path).parts, src
            if rel_path not in file_cache:
                file_cache[rel_path] = (HERE / rel_path).read_text(encoding="utf-8").splitlines()
            lines = file_cache[rel_path]
            assert 1 <= l1 <= l2 <= len(lines), (place, src, len(lines))
            disk_seg = " / ".join(lines[i - 1].strip() for i in range(l1, l2 + 1))
            assert ctx in disk_seg, f"{place}: context not found on disk at {src}: {ctx!r} vs {disk_seg!r}"

        if decision == "counted":
            assert doc != "287", "287 has no legible clear slip"
            assert src != "-" and row["clear_word"] != "-", (place, src, row["clear_word"])
            assert check_clear_word_in_context(row["clear_word"], ctx), (
                f"{place}: clear_word {row['clear_word']!r} not in context {ctx!r}"
            )
            added_by_doc[doc] += 1
        else:
            open_by_doc[doc] += 1

    assert seen == set(holes), f"missing holes: {sorted(set(holes) - seen)[:10]}"

    with_clear = key_read + sum(added_by_doc.values())
    holes_left = total - with_clear
    assert with_clear == 1559 and holes_left == 43, (with_clear, holes_left)

    print(
        f"pavia1548: by the key alone {key_read}/{total} ({key_read/total:.4f}, {len(holes)} holes); "
        f"with the six chancery slips {with_clear}/{total} ({with_clear/total:.4f}, {holes_left} holes)"
    )
    for doc in DOCS:
        n = doc_totals[doc]
        kr = doc_key_read[doc]
        wc = kr + added_by_doc[doc]
        print(
            f"  {doc}: key alone {kr}/{n} ({kr/n:.4f}) -> with slip {wc}/{n} ({wc/n:.4f}), "
            f"+{added_by_doc[doc]}, open {n - wc}"
        )

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    counted = [t for t in out["texts"] if t.get("state", "read") != "decoded, not read"]
    all_cw = sum(t["cipher_words"] for t in counted)
    all_rd = sum(t["cipher_words"] - t["holes"] for t in counted)
    assert abs(out["fraction_read"] - all_rd / all_cw) < 1e-6, out["fraction_read"]
    assert "1238" in out["fraction_read_source"] or "1,238" in out["fraction_read_source"], (
        "profile.json fraction_read_source must retain the key-alone count"
    )
    texts = {t["doc"]: t for t in out["texts"]}
    for doc in DOCS:
        n = doc_totals[doc]
        wc = doc_key_read[doc] + added_by_doc[doc]
        h = n - wc
        t = texts[doc]
        assert (t["cipher_words"], t["holes"]) == (n, h), (doc, t["cipher_words"], t["holes"], n, h)
        assert abs(t["read_share"] - wc / n) < 1e-6, (doc, t["read_share"], wc / n)

    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with texts/*/slip.txt on disk")


if __name__ == "__main__":
    main()
