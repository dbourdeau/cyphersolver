#!/usr/bin/env python3
"""Count the cipher words of kodst1920 twice: by the key alone across all 212 telegrams
(texts/*_reading.md, using the same counting rule as replay.py, unchanged) and with the
outgoing transmission drafts (koncepty) on disk for seven telegrams (texts/*_draft.txt,
listed in clear_words_2026-12-30.tsv). Verify every counted word in its context on disk,
verify 40% sentence-building states against sentences_20270102.tsv, and compare counts
against profile.json.

Run from the repository root or this folder:
    python3 targets/kodst1920/recount.py
    python3 targets/kodst1920/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DRAFT_DOCS = ("6731", "6730", "6806", "6841", "6655", "7020", "6732")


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


def reading_tokens(doc):
    text = (HERE / "texts" / f"{doc}_reading.md").read_text(encoding="utf-8").replace("\r", "")
    m = re.search(r"^## Reading[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    body = m.group(1).strip()
    toks = []
    for raw in body.split():
        if "[" in raw:
            toks.append((raw, "hole"))
        else:
            for w in re.findall(r"[^\W\d_]+", raw):
                toks.append((w, "key"))
    return toks


def check_clear_word_in_context(clear_word, context):
    if clear_word in context:
        return True
    # Join line-break hyphens (= or -) across '/ @ ' line boundaries
    joined = re.sub(r"[=-]\s*/\s*@\s*", "", context)
    cw_joined = re.sub(r"[=-]", "", clear_word)
    return cw_joined in joined


def main():
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    key_total = 0
    key_holes_total = 0
    key_per_doc = {}
    draft_holes = {}
    for t in out["texts"]:
        doc = t["doc"]
        toks = reading_tokens(doc)
        w = len(toks)
        h = sum(1 for _, st in toks if st == "hole")
        key_total += w
        key_holes_total += h
        key_per_doc[doc] = (w, h)
        if doc in DRAFT_DOCS:
            for idx, (tok, st) in enumerate(toks, 1):
                if st == "hole":
                    draft_holes[f"{doc}:{idx}"] = tok

    key_read = key_total - key_holes_total
    assert (key_read, key_total, key_holes_total) == (4495, 8472, 3977), (key_read, key_total, key_holes_total)
    assert len(draft_holes) == 35, len(draft_holes)

    cw_rows = read_tsv(HERE / "clear_words_2026-12-30.tsv")
    seen = set()
    added_by_doc = {d: 0 for d in DRAFT_DOCS}
    open_by_doc = {d: 0 for d in DRAFT_DOCS}
    file_cache = {}

    for row in cw_rows:
        place = row["place"]
        assert place in draft_holes, f"place {place} is not a drafted-telegram key-alone hole"
        assert place not in seen, f"duplicate place {place}"
        seen.add(place)
        assert row["cipher_word"] == draft_holes[place], (place, row["cipher_word"], draft_holes[place])
        doc = place.split(":", 1)[0]
        decision = row["decision"]
        assert decision in ("counted", "open"), (place, decision)

        rel_path, l1, l2 = parse_source_line(row["source_line"])
        assert rel_path == f"texts/{doc}_draft.txt", (place, rel_path)
        if rel_path not in file_cache:
            file_cache[rel_path] = (HERE / rel_path).read_text(encoding="utf-8").splitlines()
        lines = file_cache[rel_path]
        assert 1 <= l1 <= l2 <= len(lines), (place, row["source_line"], len(lines))
        disk_seg = " / ".join(lines[i - 1].strip() for i in range(l1, l2 + 1))
        ctx = row["context"]
        assert ctx in disk_seg, f"{place}: context not on disk at {row['source_line']}: {ctx!r} vs {disk_seg!r}"

        if decision == "counted":
            w = row["clear_word"].strip()
            assert w and w != "-", (place, w)
            assert check_clear_word_in_context(w, ctx), (
                f"{place}: clear_word {w!r} not in context {ctx!r}"
            )
            added_by_doc[doc] += 1
        else:
            open_by_doc[doc] += 1

    assert seen == set(draft_holes), f"missing draft holes: {sorted(set(draft_holes) - seen)}"
    total_added = sum(added_by_doc.values())
    with_clear = key_read + total_added
    holes_left = key_total - with_clear
    assert (total_added, with_clear, holes_left) == (27, 4522, 3950), (total_added, with_clear, holes_left)

    print(
        f"kodst1920: by the key alone {key_read}/{key_total} ({key_read/key_total:.4f}, {key_holes_total} holes); "
        f"with outgoing drafts {with_clear}/{key_total} ({with_clear/key_total:.4f}, {holes_left} holes)"
    )
    for doc in DRAFT_DOCS:
        w, kh = key_per_doc[doc]
        kr = w - kh
        wc = kr + added_by_doc[doc]
        print(f"  {doc}: key alone {kr}/{w} ({kr/w:.3f}) -> with draft {wc}/{w} ({wc/w:.3f}), +{added_by_doc[doc]}, open {w - wc}")

    sent_rows = {}
    with open(HERE / "sentences_20270102.tsv", encoding="utf-8") as sf:
        for sr in csv.DictReader(sf, delimiter="\t"):
            assert sr["telegram"] not in sent_rows, f"Duplicate {sr['telegram']} in sentences_20270102.tsv"
            assert sr["verdict"] in ("yes", "in part", "no"), sr
            assert sr["reason"].strip(), sr
            sent_rows[sr["telegram"]] = sr
    assert len(sent_rows) == 137, len(sent_rows)
    verdict_counts = {v: sum(1 for r in sent_rows.values() if r["verdict"] == v) for v in ("yes", "in part", "no")}
    assert verdict_counts == {"yes": 1, "in part": 37, "no": 99}, verdict_counts

    rd_w = rd_h = rd_kh = rd_n = dnr_n = 0
    for doc, (w, kh) in key_per_doc.items():
        add = added_by_doc.get(doc, 0)
        nh = kh - add
        sh = round((w - nh) / w, 3)
        t = texts[doc]
        assert (t["cipher_words"], t["holes"]) == (w, nh), (doc, t["cipher_words"], t["holes"], w, nh)
        assert abs(t["read_share"] - sh) <= 0.0005, (doc, t["read_share"], (w - nh) / w)
        if doc in sent_rows:
            assert abs(float(sent_rows[doc]["share"]) - sh) <= 0.0005, (doc, sent_rows[doc]["share"], sh)
        if (w - nh) / w < 0.40:
            assert t["state"] == "decoded, not read", (doc, t["state"], (w - nh) / w)
            dnr_n += 1
        elif doc in sent_rows:
            if sent_rows[doc]["verdict"] == "yes":
                assert t["state"] == "read in part", (doc, t["state"], sent_rows[doc])
                rd_n += 1
                rd_w += w
                rd_h += nh
                rd_kh += kh
            else:
                assert t["state"] == "decoded, not read", (doc, t["state"], sent_rows[doc])
                dnr_n += 1
        else:
            assert t["state"] in ("read", "read in part"), (doc, t["state"], (w - nh) / w)
            rd_n += 1
            rd_w += w
            rd_h += nh
            rd_kh += kh

    assert (rd_n, dnr_n) == (56, 156), (rd_n, dnr_n)
    assert (rd_w - rd_kh, rd_w - rd_h, rd_w, rd_h) == (1372, 1399, 2031, 632), (rd_w - rd_kh, rd_w - rd_h, rd_w, rd_h)
    print(
        f"  counted (>=40% & builds sentences, {rd_n} texts): key alone {rd_w - rd_kh}/{rd_w} ({(rd_w - rd_kh)/rd_w:.4f}) -> "
        f"with drafts {rd_w - rd_h}/{rd_w} ({(rd_w - rd_h)/rd_w:.4f}, {rd_h} holes); "
        f"excluded (<40% or no whole sentences, {dnr_n} texts): decoded, not read"
    )
    assert out["fraction_read"] == round((rd_w - rd_h) / rd_w, 3), out["fraction_read"]
    assert "1,399 of 2,031" in out["fraction_read_source"] and "4,495 of 8,472" in out["fraction_read_source"], (
        "profile.json fraction_read_source must report updated counted and key-alone totals"
    )

    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv, sentences_20270102.tsv and profile.json agree on disk")


if __name__ == "__main__":
    main()
