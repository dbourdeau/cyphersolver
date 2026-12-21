"""Deterministic verifier for Clave #10 (DLXXIII.1.30.15-49) P1-P2 & Sheet 2 follow-up.

License: MIT (matches repository LICENSE).
Run from inside targets/tellez1913/:  python verify_clave10_p1p2_sheet2.py
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_runs(path: Path):
    rows = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if ln.strip() and not ln.startswith("#"):
            loc, grp = ln.split("\t")
            rows.append((loc, grp.split()))
    return rows


def find_in_bravo(code: int):
    tok = str(code)
    hits = []
    for fn in ("oct8.consensus", "oct14.runs", "oct15.runs", "sib_1-29-12-30.runs", "sib_1-32-3-41_p2.runs"):
        for i, ln in enumerate((HERE / fn).read_text(encoding="utf-8").splitlines(), 1):
            if not ln.strip() or ln.startswith("#"):
                continue
            if tok in ln.replace("|", " ").replace("\t", " ").split():
                hits.append(f"{fn}:L{i}")
    return hits


def main():
    r_p1p2 = load_runs(HERE / "clave10_1-30-15-49_p1p2.runs")
    r_s2 = load_runs(HERE / "clave10_1-30-15-49_sheet2.runs")
    r_p3 = load_runs(HERE / "clave10_1-30-15-49.runs")

    assert len(r_p1p2) == 62 and sum(len(t) for _, t in r_p1p2) == 447
    assert sum(1 for _, tks in r_p1p2 for t in tks if t == "?") == 3
    assert len(r_s2) == 14 and sum(len(t) for _, t in r_s2) == 124
    assert sum(1 for _, tks in r_s2 for t in tks if t == "?") == 5
    assert len(r_p3) == 33 and sum(len(t) for _, t in r_p3) == 231

    md = (HERE / "clave10_1-30-15-49_p1p2_sheet2_decode.md").read_text(encoding="utf-8")
    for i, (loc, tks) in enumerate(r_p1p2, 1):
        pat = f"| M{i:02d} | `{loc}` | `{' '.join(tks)}` |"
        assert pat in md, f"Missing P1-P2 row: {pat}"
    for i, (loc, tks) in enumerate(r_s2, 1):
        pat = f"| S{i:02d} | `{loc}` | `{' '.join(tks)}` |"
        assert pat in md, f"Missing Sheet 2 row: {pat}"
    assert "decoded in part" in md.lower()

    # Exact scan-audit regression assertions
    assert "y solo entre Huizach" in md
    assert "con objeto de atacarla" in md
    assert "procedente de Laredo" in md and "procede ante" not in md
    assert "Si en este asunto de reparaciones no tuviera `[p]`ráctica, habría fracasado" in md
    assert "double-`a`" not in md and "march[a]-ar-a a Laredo" in md

    cp12, cs2, cp3 = defaultdict(int), defaultdict(int), defaultdict(int)
    for _, tks in r_p1p2:
        for t in tks:
            if t.isdigit(): cp12[int(t)] += 1
    for _, tks in r_s2:
        for t in tks:
            if t.isdigit(): cs2[int(t)] += 1
    for _, tks in r_p3:
        for t in tks:
            if t.isdigit(): cp3[int(t)] += 1

    with (HERE / "clave10_new_discoveries.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    assert len(rows) == 25, f"Expected 25 discovery rows, got {len(rows)}"

    disc_by_c = {int(r["code_clave10"]): r for r in rows}
    assert "after 121=nu" in disc_by_c[124]["note"]
    assert "marchara" in disc_by_c[2]["note"]

    tiers = defaultdict(int)
    for r in rows:
        c = int(r["code_clave10"])
        assert int(r["count_p1p2"]) == cp12[c]
        assert int(r["count_sheet2"]) == cs2[c]
        assert int(r["count_p3"]) == cp3[c]
        assert int(r["total_clave10"]) == cp12[c] + cs2[c] + cp3[c] >= 1
        tier = r["provenance_tier"]
        tiers[tier] += 1
        if c >= 51:
            hits = find_in_bravo(c + 1)
            if tier == "clave10_only_provisional":
                assert len(hits) == 0, f"Unexpected Bravo hit for provisional {c}: {hits}"
            elif tier in ("bravo_cross_confirmed", "bravo_cross_tentative", "bravo_table_confirmed"):
                assert len(hits) >= 1, f"Missing expected Bravo hit for {c}"

    assert "oct8.consensus:L8" in find_in_bravo(237)
    assert any(h.startswith("sib_1-32-3-41_p2.runs:") for h in find_in_bravo(167))
    assert "oct15.runs:L6" in find_in_bravo(137)
    assert len(find_in_bravo(165)) >= 2

    print("PASS: 62/62 P1-P2 (447 groups, 3 '?'), 14/14 Sheet 2 (124 groups, 5 '?'), 33/33 P3 (231 groups)")
    print(f"PASS: 25/25 discovery rows, 0 zero-occ, tiers={dict(sorted(tiers.items()))}")
    print(f"PASS: Bravo c+1 hits: 236->237 {find_in_bravo(237)}, 166->167 {find_in_bravo(167)}, 136->137 {find_in_bravo(137)}, 164->165 ({len(find_in_bravo(165))} hits)")


if __name__ == "__main__":
    main()
    sys.exit(0)
