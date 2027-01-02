#!/usr/bin/env python3
"""Count the cipher words of hyde1818 twice: by the key alone (reading_fr.md cipher
spans, split on apostrophe/hyphen, unchanged) and with the contemporary working
decipherment on f. 86r (contemporary.txt, listed in clear_words_2026-12-30.tsv).
Verify every counted word in its context on disk and compare both counts with profile.json.

Run from the repository root or this folder:
    python3 targets/hyde1818/recount.py
    python3 targets/hyde1818/recount.py --check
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


def load_reading_tokens():
    rd = (HERE / "reading_fr.md").read_text(encoding="utf-8")
    body = rd.split("## Reading\n", 1)[1].split("\n## Notes", 1)[0].strip()
    spans = re.findall(r"⟦(.*?)⟧", body, flags=re.S)
    assert len(spans) == 8, len(spans)
    tokens = []
    for sp in spans:
        for raw in sp.split():
            if "[" in raw:
                clean_in = raw.strip(".,;:?!()[]?")
                if re.search(r"[A-Za-zÀ-ÿ][’'\-][A-Za-zÀ-ÿ]", clean_in):
                    for part in re.split(r"[’'\-]", clean_in):
                        tokens.append((f"{raw} ({part})", "hole"))
                else:
                    tokens.append((raw, "hole"))
            else:
                for m in re.finditer(r"[^\W\d_]+", raw):
                    tokens.append((m.group(0), "key"))
    return tokens


def main():
    tokens = load_reading_tokens()
    total = len(tokens)
    holes = {str(idx): tok for idx, (tok, st) in enumerate(tokens, 1) if st == "hole"}
    key_read = total - len(holes)
    assert total == 114 and key_read == 86 and len(holes) == 28, (total, key_read, len(holes))

    cont_lines = (HERE / "contemporary.txt").read_text(encoding="utf-8").splitlines()
    cw_rows = read_tsv(HERE / "clear_words_2026-12-30.tsv")
    seen = set()
    counted = 0
    kept_open = 0

    for row in cw_rows:
        place = row["place"]
        assert place in holes, f"place {place} is not a key-alone hole"
        assert place not in seen, f"duplicate place {place}"
        seen.add(place)
        assert row["cipher_word"].startswith(holes[place]), (place, row["cipher_word"], holes[place])
        decision = row["decision"]
        assert decision in ("counted", "open"), (place, decision)

        rel_path, l1, l2 = parse_source_line(row["source_line"])
        assert rel_path == "contemporary.txt", rel_path
        assert 1 <= l1 <= l2 <= len(cont_lines), (place, row["source_line"], len(cont_lines))
        disk_seg = " ".join(cont_lines[i - 1].strip() for i in range(l1, l2 + 1))
        ctx = row["context"]
        assert ctx in disk_seg, f"{place}: context not on disk at {row['source_line']}: {ctx!r} vs {disk_seg!r}"

        if decision == "counted":
            w = row["clear_word"].strip()
            assert w and w != "-", (place, w)
            assert w in ctx, f"{place}: clear_word {w!r} not in context {ctx!r}"
            counted += 1
        else:
            kept_open += 1

    assert seen == set(holes), f"missing holes: {sorted(set(holes) - seen)}"
    with_clear = key_read + counted
    assert with_clear == 102 and kept_open == 12, (with_clear, kept_open)

    print(
        f"hyde1818: by the key alone {key_read}/{total} ({key_read/total:.4f}, {len(holes)} holes); "
        f"with f. 86r {with_clear}/{total} ({with_clear/total:.4f}, {kept_open} holes)"
    )

    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    assert abs(out["fraction_read"] - with_clear / total) < 1e-5, out["fraction_read"]
    assert "86" in out["fraction_read_source"], "profile.json fraction_read_source must retain key-alone count"
    t = out["texts"][0]
    assert (t["cipher_words"], t["holes"]) == (total, kept_open), t
    assert abs(t["read_share"] - with_clear / total) < 1e-5, t

    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with contemporary.txt on disk")


if __name__ == "__main__":
    main()
