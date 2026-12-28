#!/usr/bin/env python3
"""Statistical control for the 10 newly recovered Book L tables alone (#12351, PAAA RZ 201/18497, images 533-537).

Scope and honesty note:
This control tests ONLY our 10 newly recovered Book L table mappings (book_l_tables.tsv),
with ZERO tables or values from George Lasry's 33-table reconstruction.

1. Per-table comparison: for each of the 10 Book L tables, compares our chosen Sittler 1879
   table against all 90 other unassigned Sittler tables in 00..99 (91 candidates per table,
   excluding only the other 9 tables in book_l_tables.tsv) on exact line-number matches
   against the 1,288 Sittler 1879 entries already recorded in five upstream repository TSVs.
2. Combined permutation test (10,000 trials): randomly assigns 10 distinct Sittler tables
   from 00..99 to our 10 Book L tables (and separately 4 distinct Sittler tables to the 4
   verified multi-line tables alone), measuring both total distinct line hits and total
   occurrence hits in #12351.

Disclosure: because these 10 tables were selected against this partial Sittler inventory,
this is a fitted-table control rather than a blind held-out test. The 6 single-line tables
(08, 11, 38, 52, 69, 97) tie many other Sittler tables on line-hit count alone and remain
marked 'probable' until their unattested lines (0849, 1151, 3873, 5407, 5421, 6996) are
checked in the printed 1879 Sittler dictionary.
"""
import collections
import csv
import io
import math
import os
import pathlib
import random
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

SITTLER_SOURCES = [
    ("research/belgium1900_sittler_reading/book_places.tsv", "table", "line", "printed"),
    ("research/belgium1900_book_j_nine/book_places.tsv", "sittler_table", "line", "printed"),
    ("targets/joostens1900/key.tsv", "book_table", "line", "printed_entry"),
    ("targets/knobel1900/book_places.tsv", "book_table", "book_line", "printed"),
    ("targets/figaro1893rmay/key.tsv", "table", "row", "entry"),
]


def find_repo_root():
    env_root = os.environ.get("CYPHERSOLVER_ROOT")
    if env_root:
        return pathlib.Path(env_root)
    for parent in [HERE, *HERE.parents]:
        if (parent / "research" / "belgium1900_sittler_reading" / "book_places.tsv").exists():
            return parent
        if (parent / ".git").exists() and (parent / "profile.schema.json").exists():
            return parent
    raise FileNotFoundError(
        "Could not locate cyphersolver repository root. Run inside the repository or set CYPHERSOLVER_ROOT."
    )


def read_repo_text(root, rel):
    p = root / rel
    if p.exists():
        return p.read_text(encoding="utf-8", errors="replace")
    return subprocess.check_output(
        ["git", "-C", str(root), "show", f"HEAD:{rel}"],
        stderr=subprocess.DEVNULL,
    ).decode("utf-8", errors="replace")


def load_sittler_inventory(root):
    sittler = collections.defaultdict(dict)
    for rel, tcol, lcol, pcol in SITTLER_SOURCES:
        text = read_repo_text(root, rel)
        for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
            raw_t = (row.get(tcol) or "").strip()
            raw_l = (row.get(lcol) or "").strip()
            raw_p = (row.get(pcol) or "").strip()
            if not raw_t.isdigit() or not raw_l.isdigit() or not raw_p or raw_p.startswith("["):
                continue
            t = int(raw_t)
            l = raw_l.zfill(2)
            if l not in sittler[t]:
                sittler[t][l] = raw_p
    return sittler


def load_our_tables():
    tables = {}
    status = {}
    with (HERE / "book_l_tables.tsv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            tables[row["book_l_table"]] = int(row["sittler_table"])
            status[row["book_l_table"]] = row["status"]
    return tables, status


def load_observed_lines():
    by_bl = collections.defaultdict(collections.Counter)
    for line in (HERE / "transcription_533.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        for tok in s.split():
            if re.fullmatch(r"\d{4}", tok):
                by_bl[tok[:2]][tok[2:]] += 1
    return by_bl


def permutation_test(subset, by_bl, sittler, n_perm=10000, seed=20261228):
    bls = sorted(subset.keys())
    real_d = sum(sum(1 for l in by_bl[bl] if l in sittler[subset[bl]]) for bl in bls)
    real_o = sum(sum(c for l, c in by_bl[bl].items() if l in sittler[subset[bl]]) for bl in bls)
    rng = random.Random(seed)
    pool = list(range(100))
    ds, os_ = [], []
    ex_d = ex_o = 0
    for _ in range(n_perm):
        sample = rng.sample(pool, len(bls))
        d = sum(sum(1 for l in by_bl[bl] if l in sittler[st]) for bl, st in zip(bls, sample))
        o = sum(sum(c for l, c in by_bl[bl].items() if l in sittler[st]) for bl, st in zip(bls, sample))
        ds.append(d)
        os_.append(o)
        if d >= real_d:
            ex_d += 1
        if o >= real_o:
            ex_o += 1
    md = sum(ds) / n_perm
    sd = math.sqrt(sum((x - md) ** 2 for x in ds) / n_perm)
    mo = sum(os_) / n_perm
    so = math.sqrt(sum((x - mo) ** 2 for x in os_) / n_perm)
    return {
        "real_d": real_d,
        "null_d_mean": md,
        "null_d_sd": sd,
        "null_d_max": max(ds),
        "z_d": (real_d - md) / sd if sd else 0.0,
        "ex_d": ex_d,
        "real_o": real_o,
        "null_o_mean": mo,
        "null_o_sd": so,
        "null_o_max": max(os_),
        "z_o": (real_o - mo) / so if so else 0.0,
        "ex_o": ex_o,
        "n_perm": n_perm,
    }


def main():
    root = find_repo_root()
    sittler = load_sittler_inventory(root)
    tables, status = load_our_tables()
    by_bl = load_observed_lines()

    total_entries = sum(len(v) for v in sittler.values())
    print(f"Book L (#12351) control on 10 newly recovered tables alone (ZERO Lasry tables)")
    print(f"Upstream Sittler 1879 inventory: {total_entries} entries across {len(sittler)} tables")
    print()
    print("Per-table comparison vs all 90 other unassigned Sittler tables (91 candidates each):")
    print("BL  Sittler  status    distinct_hits  occ_hits  rank  better  tied  matched_entries")
    for bl in sorted(tables.keys()):
        st = tables[bl]
        lines = by_bl[bl]
        obs_d = sorted(lines.keys())
        obs_o = sum(lines.values())
        other_assigned = set(tables.values()) - {st}
        cands = [t for t in range(100) if t not in other_assigned]
        chosen_d = sum(1 for l in obs_d if l in sittler[st])
        chosen_o = sum(c for l, c in lines.items() if l in sittler[st])
        better = 0
        tied = 0
        for t in cands:
            d = sum(1 for l in obs_d if l in sittler[t])
            o = sum(c for l, c in lines.items() if l in sittler[t])
            if (d, o) > (chosen_d, chosen_o):
                better += 1
            elif (d, o) == (chosen_d, chosen_o):
                tied += 1
        rank = better + 1
        matched = ", ".join(f"{l}={sittler[st][l]}" for l in obs_d if l in sittler[st])
        print(
            f"{bl}  {st:02d}       {status[bl]:8s}  {chosen_d}/{len(obs_d):<11d}  "
            f"{chosen_o}/{obs_o:<6d}  {rank:<4d}  {better:<6d}  {tied:<4d}  {matched}"
        )

    print()
    ver_tables = {bl: st for bl, st in tables.items() if status[bl] == "verified"}
    for label, sub in [
        ("All 10 new tables (4 verified + 6 probable)", tables),
        ("4 verified multi-line tables only (without 6 probable)", ver_tables),
    ]:
        res = permutation_test(sub, by_bl, sittler)
        print(f"Combined permutation test — {label} ({res['n_perm']} random assignments from 00..99):")
        print(
            f"  Distinct line hits: real={res['real_d']} vs null={res['null_d_mean']:.3f} +/- {res['null_d_sd']:.3f} "
            f"(max={res['null_d_max']}), z={res['z_d']:.2f}, exceedances={res['ex_d']}/{res['n_perm']}"
        )
        print(
            f"  Occurrence hits:    real={res['real_o']} vs null={res['null_o_mean']:.3f} +/- {res['null_o_sd']:.3f} "
            f"(max={res['null_o_max']}), z={res['z_o']:.2f}, exceedances={res['ex_o']}/{res['n_perm']}"
        )
        assert res["z_d"] >= 4.0 and res["ex_d"] == 0, f"Control failed on {label}"


if __name__ == "__main__":
    main()
