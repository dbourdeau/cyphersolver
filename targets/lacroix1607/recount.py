#!/usr/bin/env python3
"""Count the cipher groups of lacroix1607 twice: by the clerk's glosses alone
(decryption.tsv status=strict, unchanged) and with the contemporary clear leaf on f. 62
(verification_kubafracek/slip_f62.txt, listed in clear_words_2026-12-30.tsv). Verify
every counted word in its context on disk and compare both counts against profile.json.

Run from the repository root or this folder:
    python3 targets/lacroix1607/recount.py
    python3 targets/lacroix1607/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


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
    dec_rows = [r for r in read_tsv(HERE / "decryption.tsv") if r["status"] != "clear"]
    total = len(dec_rows)
    key_read = sum(1 for r in dec_rows if r["status"] == "strict")
    non_strict = {}
    for idx, r in enumerate(dec_rows, 1):
        if r["status"] != "strict":
            non_strict[f"{idx} ({r['id']})"] = r
    assert total == 170 and key_read == 150 and len(non_strict) == 20, (total, key_read, len(non_strict))

    cw_rows = read_tsv(HERE / "clear_words_2026-12-30.tsv")
    seen = set()
    counted = 0
    kept_open = 0
    file_cache = {}

    for row in cw_rows:
        place = row["place"]
        assert place in non_strict, f"place {place} is not a non-strict cipher group"
        assert place not in seen, f"duplicate place {place}"
        seen.add(place)
        drow = non_strict[place]
        assert drow["reading"] in row["cipher_word"] and drow["cipher"] in row["cipher_word"], (
            place, row["cipher_word"], drow
        )
        decision = row["decision"]
        assert decision in ("counted", "open"), (place, decision)

        rel_path, l1, l2 = parse_source_line(row["source_line"])
        assert rel_path == "verification_kubafracek/slip_f62.txt", rel_path
        if rel_path not in file_cache:
            file_cache[rel_path] = (HERE / rel_path).read_text(encoding="utf-8").splitlines()
        lines = file_cache[rel_path]
        assert 1 <= l1 <= l2 <= len(lines), (place, row["source_line"], len(lines))
        disk_seg = " ".join(lines[i - 1].strip() for i in range(l1, l2 + 1))
        ctx = row["context"]
        assert ctx in disk_seg, f"{place}: context not on disk at {row['source_line']}: {ctx!r} vs {disk_seg!r}"

        if decision == "counted":
            w = row["clear_word"].strip()
            assert w and w != "-", (place, w)
            assert re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", ctx), (
                f"{place}: clear_word {w!r} not in context {ctx!r}"
            )
            counted += 1
        else:
            kept_open += 1

    assert seen == set(non_strict), f"missing groups: {sorted(set(non_strict) - seen)}"
    with_clear = key_read + counted
    assert with_clear == 164 and kept_open == 6, (with_clear, kept_open)

    print(
        f"lacroix1607: by the glosses alone {key_read}/{total} ({key_read/total:.4f}, {len(non_strict)} open); "
        f"with clear leaf f. 62 {with_clear}/{total} ({with_clear/total:.4f}, {kept_open} open; "
        f"162/170 = 0.9529 without the two 1-letter slips M04.04 and M11.06)"
    )

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    assert abs(out["fraction_read"] - with_clear / total) < 1e-4, out["fraction_read"]
    assert "150" in out["fraction_read_source"], "profile.json fraction_read_source must retain key-alone count"
    t = out["texts"][0]
    assert (t["cipher_words"], t["holes"]) == (total, kept_open), t
    assert abs(t["read_share"] - round(with_clear / total, 3)) <= 0.001, t

    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with verification_kubafracek/slip_f62.txt")


if __name__ == "__main__":
    main()
