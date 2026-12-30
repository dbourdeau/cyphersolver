#!/usr/bin/env python3
"""Count the grid cells of kanawha1863 twice: by the strict image/key integration
count alone (256 of 270 = 0.948) and with Scammon headquarters' 1863 decipherment
grid GLC02414.114 for GLC02414.341 (260 of 270 = 0.963; clear_words_2026-12-30.tsv).
Compare the second count with profile.json.

Run from the repository root or this folder:
    python3 targets/kanawha1863/recount.py
    python3 targets/kanawha1863/recount.py --check
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

STRICT = {
    "GLC02414.341": (32, 36),
    "GLC02414.229": (71, 72),
    "GLC02414.344": (54, 54),
    "GLC02414.185": (66, 66),
    "GLC02414.339": (33, 42),
}


def load_grid_114():
    grid = []
    for l in (HERE / "contemporary/GLC02414.114.txt").read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"):
            continue
        # Remove struck false starts in the 7th column [~...~] and trailing duplicate token
        clean = re.sub(r"\[~[^~]*~\]\s*\S*", "", l).strip()
        toks = clean.split()
        assert len(toks) == 6, (l, toks)
        grid.append(toks)
    assert len(grid) == 6, len(grid)
    return grid


def load_tsv(name):
    lines = [l for l in (HERE / name).read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t"))


def main():
    grid = load_grid_114()
    cw_rows = load_tsv("clear_words_2026-12-30.tsv")
    seen = set()
    for row in cw_rows:
        assert row["doc"] == "GLC02414.341", row
        r, c = int(row["row"]), int(row["col"])
        assert (r, c) not in seen, (r, c)
        seen.add((r, c))
        assert (r - 1) * 6 + c == int(row["grid_pos"]), row
        assert grid[r - 1][c - 1] == row["clear word"], (grid[r - 1][c - 1], row["clear word"])
        assert " ".join(grid[r - 1]) == row["row in .114"], (" ".join(grid[r - 1]), row["row in .114"])

    added = {"GLC02414.341": len(seen)}
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    out = prof["outcome"]
    texts = {t["doc"]: t for t in out["texts"]}

    tot_w = tot_key = tot_both = 0
    for doc, (kr, nw) in STRICT.items():
        br = kr + added.get(doc, 0)
        print(f"{doc:14s}: strict key/image {kr:2d}/{nw:2d} ({kr/nw:.3f}), "
              f"with .114 clear grid {br:2d}/{nw:2d} ({br/nw:.3f})")
        t = texts[doc]
        assert t["read_share"] == round(br / nw, 3), (doc, t["read_share"], round(br / nw, 3))
        tot_w += nw
        tot_key += kr
        tot_both += br

    print(f"{'all 5':14s}: strict key/image {tot_key:3d}/{tot_w:3d} ({tot_key/tot_w:.3f}), "
          f"with .114 clear grid {tot_both:3d}/{tot_w:3d} ({tot_both/tot_w:.3f})")
    assert out["fraction_read"] == round(tot_both / tot_w, 3), out["fraction_read"]
    if "--check" in sys.argv:
        print("OK: clear_words_2026-12-30.tsv and profile.json agree with contemporary/GLC02414.114.txt")


if __name__ == "__main__":
    main()
