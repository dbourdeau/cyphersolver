#!/usr/bin/env python3
"""
Held-out permutation control for Kod St I key expansion entries, evaluated
strictly on the repository's 212 dispatches in ../../targets/kodst1920/texts/ against
../../lang/lexicons/pl.json.gz.

Zero-leakage design:
- All 103 entries (30 in new_key_rows.tsv + 73 in grade_c_promotions.tsv) were
  derived on 113 disjoint CAW-WBH archive dispatches with 0/113 overlap with
  ../../targets/kodst1920/texts/ (212 dispatches).
- Evaluation reads ONLY repository files via relative paths:
    ../../targets/kodst1920/key.tsv
    ../../targets/kodst1920/texts/*_decryption.txt
    ../../lang/lexicons/pl.json.gz
    ./new_key_rows.tsv
    ./grade_c_promotions.tsv
- Confirmed neighbor units are restricted strictly to Grade A/B entries in
  ../../targets/kodst1920/key.tsv EXCLUDING all 103 tested units (including the 3 disputed Grade-B
  entries), so no tested unit can validate itself or another tested unit.
- Standalone words without neighbor combination or ^N cut do NOT score, so the
  value-to-code permutation test is strictly non-trivial.
"""

import glob
import gzip
import json
import os
import random
import re
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_TSV = os.path.normpath(os.path.join(HERE, "..", "..", "targets", "kodst1920", "key.tsv"))
TEXTS_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "targets", "kodst1920", "texts"))
LEX_PATH = os.path.normpath(os.path.join(HERE, "..", "..", "lang", "lexicons", "pl.json.gz"))
NEW_ROWS_TSV = os.path.join(HERE, "new_key_rows.tsv")
PROMOS_TSV = os.path.join(HERE, "grade_c_promotions.tsv")
REPORT_JSON = os.path.join(HERE, "heldout_control_report.json")

N_TRIALS = 5000
SEED = 42

FOLD = str.maketrans("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ", "acelnoszzacelnoszz")


def fold_pl(text):
    return text.lower().translate(FOLD)


def is_alpha_val(val):
    return bool(val) and all(ch.isalpha() for ch in val)


def read_tsv(path):
    rows = []
    header = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("\t")
            if header is None:
                header = parts
                continue
            rows.append(dict(zip(header, parts)))
    return rows


def load_lexicon(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        raw = data["words"] if "words" in data else list(data.keys())
    else:
        raw = data
    return {fold_pl(w) for w in raw if isinstance(w, str)}


def load_main_streams(texts_dir):
    streams = {}
    for fp in sorted(glob.glob(os.path.join(texts_dir, "*_decryption.txt"))):
        doc = os.path.basename(fp).replace("_decryption.txt", "")
        seq = []
        with open(fp, encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\r\n")
                if not line.strip() or line.startswith("#"):
                    continue
                parts = line.split("\t")
                if len(parts) < 3 or parts[0] == "-":
                    continue
                seq.append(parts[2])
        streams[doc] = seq
    return streams


def build_occ_records(streams, target_codes, confirmed):
    recs = []
    for doc, seq in sorted(streams.items()):
        n = len(seq)
        for i, u in enumerate(seq):
            if u not in target_codes:
                continue
            cut_n = None
            r_start = i + 1
            if i + 1 < n and seq[i + 1] in confirmed and re.fullmatch(r"\^\d+", confirmed[seq[i + 1]]):
                cut_n = int(confirmed[seq[i + 1]][1:])
                r_start = i + 2
            l1 = l2 = ""
            if i - 1 >= 0 and seq[i - 1] in confirmed and is_alpha_val(confirmed[seq[i - 1]]):
                l1 = fold_pl(confirmed[seq[i - 1]])
                if i - 2 >= 0 and seq[i - 2] in confirmed and is_alpha_val(confirmed[seq[i - 2]]):
                    l2 = fold_pl(confirmed[seq[i - 2]])
            r1 = r2 = ""
            if r_start < n and seq[r_start] in confirmed and is_alpha_val(confirmed[seq[r_start]]):
                r1 = fold_pl(confirmed[seq[r_start]])
                if r_start + 1 < n and seq[r_start + 1] in confirmed and is_alpha_val(confirmed[seq[r_start + 1]]):
                    r2 = fold_pl(confirmed[seq[r_start + 1]])
            recs.append((doc, u, cut_n, l2, l1, r1, r2))
    return recs


def score_morphological(recs, mapping, pl_set):
    hits = 0
    for _doc, u, cut_n, l2, l1, r1, r2 in recs:
        val = mapping[u]
        if cut_n is not None:
            if len(val) < cut_n:
                continue
            vn = fold_pl(val[:cut_n])
            if len(vn) >= 4 and vn in pl_set:
                hits += 1
                continue
        else:
            vn = fold_pl(val)
        matched = False
        l_opts = [l2 + l1, l1, ""] if l2 else ([l1, ""] if l1 else [""])
        r_opts = [r1 + r2, r1, ""] if r2 else ([r1, ""] if r1 else [""])
        for lp in l_opts:
            for rp in r_opts:
                if not lp and not rp:
                    continue
                w = lp + vn + rp
                if len(w) >= 4 and w in pl_set:
                    matched = True
                    break
                if lp and not rp and vn in ("ch", "m", "i", "go", "c"):
                    for v_ins in ("i", "y", "a", "e", "o"):
                        if len(lp + v_ins + vn) >= 4 and (lp + v_ins + vn) in pl_set:
                            matched = True
                            break
                    if matched:
                        break
            if matched:
                break
        if matched:
            hits += 1
    return hits


def run_perm_test(label, mapping, streams, confirmed, pl_set):
    present_codes = sorted(u for u in mapping if any(u in seq for seq in streams.values()))
    sub_map = {u: mapping[u] for u in present_codes}
    recs = build_occ_records(streams, set(present_codes), confirmed)
    obs = score_morphological(recs, sub_map, pl_set)

    rng = random.Random(SEED)
    vals = [sub_map[c] for c in present_codes]
    null_scores = []
    exceed = 0
    for _ in range(N_TRIALS):
        pv = vals[:]
        rng.shuffle(pv)
        pmap = dict(zip(present_codes, pv))
        sc = score_morphological(recs, pmap, pl_set)
        null_scores.append(sc)
        if sc >= obs:
            exceed += 1

    mean_n = statistics.mean(null_scores)
    sd_n = statistics.stdev(null_scores)
    z = (obs - mean_n) / sd_n if sd_n > 0 else float("inf")
    p_upper = (exceed + 1) / (N_TRIALS + 1)
    rate = round(100.0 * obs / len(recs), 1) if recs else 0.0

    print(f"[{label}]")
    print(f"  Present entries: {len(present_codes)}/{len(mapping)}, Occurrences: {len(recs)}")
    print(f"  Observed morphological lexicon hits: {obs} ({rate:.1f}%)")
    print(f"  Null mean +/- sd ({N_TRIALS} trials): {mean_n:.2f} +/- {sd_n:.2f} (max null = {max(null_scores)})")
    print(f"  z-score = {z:.2f}, exceedances = {exceed}/{N_TRIALS}, p <= {p_upper:.4f}")

    return {
        "label": label,
        "present_entries": len(present_codes),
        "total_entries": len(mapping),
        "occurrences": len(recs),
        "observed_hits": obs,
        "hit_rate_pct": rate,
        "null_mean": round(mean_n, 2),
        "null_sd": round(sd_n, 2),
        "null_max": max(null_scores),
        "z_score": round(z, 2),
        "exceedances": exceed,
        "n_trials": N_TRIALS,
        "p_upper": round(p_upper, 4),
    }


def main():
    pl_set = load_lexicon(LEX_PATH)
    key_rows = read_tsv(KEY_TSV)
    new_rows = read_tsv(NEW_ROWS_TSV)
    promo_rows = read_tsv(PROMOS_TSV)
    streams = load_main_streams(TEXTS_DIR)

    tier2_map = {r["unit"]: r["value"] for r in new_rows}
    tier1_map = {r["unit"]: r["value"] for r in promo_rows}
    all_map = {**tier1_map, **tier2_map}

    # Strict confirmed neighbor set: Grade A/B in ../../targets/kodst1920/key.tsv excluding all 103 tested units
    confirmed = {
        r["unit"]: r["value"].strip()
        for r in key_rows
        if r["grade"] in ("A", "B") and r["value"].strip() and r["unit"] not in all_map
    }

    print(f"Loaded {len(streams)} dispatches from ../../targets/kodst1920/texts/")
    print(f"Loaded {len(pl_set)} folded Polish words from ../../lang/lexicons/pl.json.gz")
    print(f"Confirmed Grade A/B neighbor units (excluding tested 103): {len(confirmed)}\n")

    res_all = run_perm_test("ALL 85 PRESENT ENTRIES (12 New Blank + 73 Grade-C/Disputed-B)", all_map, streams, confirmed, pl_set)
    print()
    res_t1 = run_perm_test("73 GRADE-C / DISPUTED GRADE-B PROMOTIONS (grade_c_promotions.tsv)", tier1_map, streams, confirmed, pl_set)
    print()
    res_t2 = run_perm_test("12 BRAND-NEW UNVALUED ENTRIES IN ../../targets/kodst1920/texts/ (new_key_rows.tsv)", tier2_map, streams, confirmed, pl_set)
    print()

    # 50/50 split of ../../targets/kodst1920/texts/ (first 106 vs second 106 sorted by doc ID)
    sorted_docs = sorted(streams.keys())
    mid = len(sorted_docs) // 2
    half1_streams = {d: streams[d] for d in sorted_docs[:mid]}
    half2_streams = {d: streams[d] for d in sorted_docs[mid:]}
    res_h1 = run_perm_test(f"SPLIT HALF 1 ({len(half1_streams)} dispatches: {sorted_docs[0]}..{sorted_docs[mid-1]})", all_map, half1_streams, confirmed, pl_set)
    print()
    res_h2 = run_perm_test(f"SPLIT HALF 2 ({len(half2_streams)} dispatches: {sorted_docs[mid]}..{sorted_docs[-1]})", all_map, half2_streams, confirmed, pl_set)

    report = {
        "corpus": "../../targets/kodst1920/texts/ (212 dispatches from targets/kodst1920)",
        "lexicon": "../../lang/lexicons/pl.json.gz",
        "lexicon_folded_words": len(pl_set),
        "dispatches_evaluated": len(streams),
        "confirmed_neighbor_units": len(confirmed),
        "seed": SEED,
        "n_trials": N_TRIALS,
        "all_85_present": res_all,
        "grade_c_promotions_73": res_t1,
        "new_unvalued_12_present": res_t2,
        "split_half_1": res_h1,
        "split_half_2": res_h2,
    }
    with open(REPORT_JSON, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"\nWrote {os.path.basename(REPORT_JSON)}")


if __name__ == "__main__":
    main()
