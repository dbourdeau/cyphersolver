#!/usr/bin/env python3
"""Count the cipher words of santacruz1634 twice: by the key alone across all six letters
(vandergalien/*/words.tsv, unchanged) and with the clear passage of signed duplicate D.117
(vandergalien/5484/D117/transcription.txt, listed in clear_words_2026-12-30.tsv) for D.118.
Verify every counted word in its context on disk and compare both counts with profile.json.

Run from the repository root or this folder:
    python3 targets/santacruz1634/recount.py
    python3 targets/santacruz1634/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = (
    ("santa-cruz-c51-d113", "4401", "D.113"),
    ("santa-cruz-c51-d99", "4399", "D.99"),
    ("santa-cruz-c51-d107", "4400", "D.107"),
    ("santa-cruz-c51-d118", "5484", "D.118"),
    ("santa-cruz-c51-d143", "4402", "D.143"),
    ("santa-cruz-c51-d145", "4403", "D.145"),
)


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


def main():
    per_doc = {}
    d118_holes = {}
    for doc_id, folder, label in LETTERS:
        wrows = read_tsv(HERE / "vandergalien" / folder / "words.tsv")
        sure = sum(len(r["word"].split()) for r in wrows if r["status"] == "sure")
        tot = sum(len(r["word"].split()) for r in wrows)
        per_doc[doc_id] = (sure, tot, label)
        if folder == "5484":
            for idx, r in enumerate(wrows, 1):
                if r["status"] != "sure":
                    loc = r["location"].replace("\u2013", "-")
                    d118_holes[f"D.118:{idx} ({loc})"] = r

    key_total = sum(v[1] for v in per_doc.values())
    key_sure = sum(v[0] for v in per_doc.values())
    assert (key_sure, key_total) == (620, 657), (key_sure, key_total)
    assert per_doc["santa-cruz-c51-d118"][:2] == (16, 19) and len(d118_holes) == 3

    cw_rows = read_tsv(HERE / "clear_words_2026-12-30.tsv")
    seen = set()
    counted = 0
    kept_open = 0
    file_cache = {}

    for row in cw_rows:
        place = row["place"]
        assert place in d118_holes, f"place {place} is not a D.118 key-alone hole"
        assert place not in seen, f"duplicate place {place}"
        seen.add(place)
        wrow = d118_holes[place]
        assert wrow["word"] in row["cipher_word"] and wrow["groups"] in row["cipher_word"], (
            place, row["cipher_word"], wrow
        )
        decision = row["decision"]
        assert decision in ("counted", "open"), (place, decision)

        rel_path, l1, l2 = parse_source_line(row["source_line"])
        assert rel_path == "vandergalien/5484/D117/transcription.txt", rel_path
        if rel_path not in file_cache:
            file_cache[rel_path] = (HERE / rel_path).read_text(encoding="utf-8").splitlines()
        lines = file_cache[rel_path]
        assert 1 <= l1 <= l2 <= len(lines), (place, row["source_line"], len(lines))
        disk_seg = " ".join(lines[i - 1].strip() for i in range(l1, l2 + 1))
        ctx = row["context"]
        assert ctx in disk_seg, f"{place}: context not on disk at {row['source_line']}: {ctx!r} vs {disk_seg!r}"

        if decision == "counted":
            w = row["clear_word"].strip()
            assert re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", ctx), (
                f"{place}: clear_word {w!r} not in context {ctx!r}"
            )
            counted += 1
        else:
            kept_open += 1

    assert seen == set(d118_holes), f"missing D.118 holes: {sorted(set(d118_holes) - seen)}"
    d118_new = per_doc["santa-cruz-c51-d118"][0] + counted
    folder_new = key_sure + counted
    assert d118_new == 18 and kept_open == 1 and folder_new == 622, (d118_new, kept_open, folder_new)

    print(
        f"santacruz1634: by the key alone {key_sure}/{key_total} ({key_sure/key_total:.4f}; D.118 16/19 = 0.8421); "
        f"with duplicate D.117 {folder_new}/{key_total} ({folder_new/key_total:.4f}; D.118 {d118_new}/19 = {d118_new/19:.4f}, {kept_open} hole)"
    )

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    # The folder share also holds turin1633/ (59 of 59 words, read from the decipherment of the time; turin1633/count.py).
    assert out["fraction_read"] == round((folder_new + 59) / (key_total + 59), 3), out["fraction_read"]
    assert "620" in out["fraction_read_source"], "profile.json fraction_read_source must retain key-alone count"
    texts = {t["doc"]: t for t in out["texts"]}
    d118_t = texts["santa-cruz-c51-d118"]
    assert d118_t["read_share"] == round(d118_new / 19, 3), d118_t
    assert (d118_t["cipher_words"], d118_t["holes"]) == (19, kept_open), d118_t

    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with vandergalien/5484/D117/transcription.txt")


if __name__ == "__main__":
    main()
