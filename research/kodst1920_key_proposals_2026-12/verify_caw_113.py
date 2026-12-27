#!/usr/bin/env python3
"""
Repository-only verification of all 103 Kod St I key proposals/confirmations
(73 in grade_c_promotions.tsv + 30 in new_key_rows.tsv) against the 113
disjoint CAW-WBH archive dispatches packaged in ./dispatches_113/.

What this script checks and generates:
1. Decodes all 113 raw 5-digit archival transcriptions in ./dispatches_113/
   into 4-digit Kod St I code units using the per-sheet indicator & digit maps
   recorded in ./dispatches_113_index.tsv.
2. Verifies exact dispatch counts and occurrence counts on the 113 CAW-WBH
   dispatches for all 73 entries in ./grade_c_promotions.tsv and all 30 entries
   in ./new_key_rows.tsv (including the 18 units absent from
   ../../targets/kodst1920/key.tsv).
3. Writes ./promotions_73_caw_evidence.tsv and ./new_30_caw_evidence.tsv,
   citing 2-3 (or all, when <= 3) disjoint CAW-WBH dispatches per entry with
   exact decoded Polish tokens before and after each occurrence using ONLY
   ../../targets/kodst1920/key.tsv (Grade A/B/C) plus the tested value.
4. Runs a genuinely held-out 5,000-trial morphological permutation control on
   the 113 disjoint CAW-WBH dispatches for the 73 existing entries (whose
   values were originally set from ../../targets/kodst1920/texts/, making this
   113-dispatch CAW-WBH corpus an independent test set) and for the 30 proposed
   new entries, saving ./caw_113_verification_report.json.
"""

import gzip
import json
import os
import random
import re
import statistics
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
KEY_TSV = os.path.normpath(os.path.join(HERE, "..", "..", "targets", "kodst1920", "key.tsv"))
TEXTS_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "targets", "kodst1920", "texts"))
LEX_PATH = os.path.normpath(os.path.join(HERE, "..", "..", "lang", "lexicons", "pl.json.gz"))
INDEX_TSV = os.path.join(HERE, "dispatches_113_index.tsv")
NEW_ROWS_TSV = os.path.join(HERE, "new_key_rows.tsv")
PROMOS_TSV = os.path.join(HERE, "grade_c_promotions.tsv")
PROMOS_EVID_TSV = os.path.join(HERE, "promotions_73_caw_evidence.tsv")
NEW_EVID_TSV = os.path.join(HERE, "new_30_caw_evidence.tsv")
REPORT_JSON = os.path.join(HERE, "caw_113_verification_report.json")

N_TRIALS = 5000
SEED = 42
FOLD = str.maketrans("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ", "acelnoszzacelnoszz")


def fold_pl(text: str) -> str:
    return text.lower().translate(FOLD)


def is_alpha_val(val: str) -> bool:
    return bool(val) and all(ch.isalpha() for ch in val)


def read_tsv(path: str):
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


def load_lexicon(path: str):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        raw = data["words"] if "words" in data else list(data.keys())
    else:
        raw = data
    return {fold_pl(w) for w in raw if isinstance(w, str)}


def decode_dispatch_units(txt_path: str, packing: str, switch_group: str, segments: list):
    toks = []
    with open(txt_path, encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            toks.extend(s.split())

    out_units = []
    if segments and "token_start" in segments[0]:
        for seg_info in segments:
            perm = [int(x) for x in seg_info["perm"]]
            rseg = toks[seg_info["token_start"] : seg_info["token_end"]]
            if packing == "5digit":
                norm_seg = [
                    ("?" + g if len(g) == 4 and "?" not in g and gi < len(rseg) - 1 else g)
                    for gi, g in enumerate(rseg)
                ]
                st = "".join(norm_seg)
                r4 = [st[i : i + 4] for i in range(0, len(st) - 3, 4)]
            else:
                r4 = [g for g in rseg if len(g) == 4]
            for cu in r4:
                if "?" in cu or not cu.isdigit():
                    mu = "".join("?" if (not c.isdigit()) else str(perm[int(c)]) for c in cu)
                else:
                    mu = "".join(str(perm[int(c)]) for c in cu)
                out_units.append(mu)
        return out_units

    if switch_group and switch_group in toks[1:]:
        sp = toks.index(switch_group, 1)
        raw_segs = [toks[1:sp], toks[sp + 1 :]]
    else:
        raw_segs = [toks[1:]]

    for seg_info, rseg in zip(segments, raw_segs):
        perm = [int(x) for x in seg_info["perm"]]
        if packing == "5digit":
            norm_seg = [("?" + g if len(g) == 4 and "?" not in g else g) for g in rseg]
            st = "".join(norm_seg)
            r4 = [st[i : i + 4] for i in range(0, len(st) - 3, 4)]
        else:
            r4 = [g for g in rseg if len(g) == 4]
        for cu in r4:
            if "?" in cu or not cu.isdigit():
                mu = "".join("?" if (not c.isdigit()) else str(perm[int(c)]) for c in cu)
            else:
                mu = "".join(str(perm[int(c)]) for c in cu)
            out_units.append(mu)
    return out_units


def load_caw_streams():
    idx_rows = read_tsv(INDEX_TSV)
    streams = {}
    meta = {}
    for r in idx_rows:
        cat_id = r["catalogue_id"]
        txt_path = os.path.join(HERE, r["file"])
        segs = json.loads(r["segments_json"])
        units = decode_dispatch_units(txt_path, r["packing"], r["switch_group"], segs)
        streams[cat_id] = units
        meta[cat_id] = r
    return streams, meta


def render_token(u: str, base_vals: dict, tested_unit: str, tested_val: str) -> str:
    if "?" in u:
        return f"[{u}]"
    if u == tested_unit:
        return f"**{tested_val}**"
    v = base_vals.get(u, "")
    return v if v else f"[{u}]"


def format_context(seq: list, pos: int, base_vals: dict, tested_unit: str, tested_val: str, window: int = 5):
    lo = max(0, pos - window)
    hi = min(len(seq), pos + window + 1)
    before = " ".join(render_token(seq[j], base_vals, tested_unit, tested_val) for j in range(lo, pos))
    after = " ".join(render_token(seq[j], base_vals, tested_unit, tested_val) for j in range(pos + 1, hi))
    # Count known tokens in window to prefer the clearest examples when >3 dispatches exist
    known_neighbors = sum(
        1 for j in range(lo, hi) if j != pos and "?" not in seq[j] and bool(base_vals.get(seq[j], ""))
    )
    return before, after, known_neighbors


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


def write_evidence_tsv(out_path, rows, streams, meta, base_vals, max_dispatches=3):
    # Index occurrences by unit -> list of (cat_id, pos)
    by_unit = defaultdict(list)
    for cat_id, seq in sorted(streams.items(), key=lambda kv: int(kv[0])):
        for pos, u in enumerate(seq):
            by_unit[u].append((cat_id, pos))

    header = [
        "unit",
        "value",
        "caw_dispatches_verified",
        "caw_occ_verified",
        "catalogue_id",
        "dispatch_no",
        "unit_pos",
        "decoded_before",
        "decoded_after",
        "shelfmark",
    ]
    out_lines = ["\t".join(header)]
    mismatches = []
    for r in rows:
        u = r["unit"]
        val = r["value"]
        occs = by_unit.get(u, [])
        # Group by dispatch
        by_disp = defaultdict(list)
        for cat_id, pos in occs:
            by_disp[cat_id].append(pos)
        n_disp = len(by_disp)
        n_occ = len(occs)
        if "caw_dispatches" in r:
            exp_d = int(r["caw_dispatches"])
            exp_o = int(r["caw_occ"])
            if n_disp != exp_d or n_occ != exp_o:
                mismatches.append((u, val, exp_d, n_disp, exp_o, n_occ))

        # Pick best representative occurrence per dispatch (most known neighbors), then top max_dispatches dispatches
        candidates = []
        for cat_id, positions in by_disp.items():
            best = None
            for pos in positions:
                before, after, known_n = format_context(streams[cat_id], pos, base_vals, u, val, window=5)
                cand = (known_n, -int(cat_id), -pos, cat_id, pos, before, after)
                if best is None or cand > best:
                    best = cand
            candidates.append(best)
        candidates.sort(reverse=True)
        chosen = candidates[:max_dispatches]
        # Sort chosen cleanly by catalogue_id ascending
        chosen.sort(key=lambda x: (int(x[3]), x[4]))

        for _kn, _negc, _negp, cat_id, pos, before, after in chosen:
            m = meta[cat_id]
            out_lines.append(
                "\t".join(
                    [
                        u,
                        val,
                        str(n_disp),
                        str(n_occ),
                        cat_id,
                        m["dispatch_no"],
                        str(pos + 1),
                        before,
                        after,
                        m["shelfmark"],
                    ]
                )
            )
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out_lines) + "\n")
    return mismatches


def main():
    pl_set = load_lexicon(LEX_PATH)
    key_rows = read_tsv(KEY_TSV)
    new_rows = read_tsv(NEW_ROWS_TSV)
    promo_rows = read_tsv(PROMOS_TSV)
    streams, meta = load_caw_streams()

    # Check 0 overlap with ../../targets/kodst1920/texts/
    main_ids = {
        fn.replace("_decryption.txt", "")
        for fn in os.listdir(TEXTS_DIR)
        if fn.endswith("_decryption.txt")
    }
    overlap = sorted(set(streams.keys()) & main_ids)
    print(f"Loaded {len(streams)} CAW-WBH dispatches from {os.path.basename(INDEX_TSV)}")
    print(f"Overlap with ../../targets/kodst1920/texts/ ({len(main_ids)} dispatches): {len(overlap)} {overlap}")
    total_units = sum(len(s) for s in streams.values())
    clean_units = sum(1 for s in streams.values() for u in s if "?" not in u)
    print(f"Total decoded 4-digit units: {total_units} ({clean_units} clean, {total_units - clean_units} with '?')\n")

    tier2_map = {r["unit"]: r["value"] for r in new_rows}
    tier1_map = {r["unit"]: r["value"] for r in promo_rows}
    all_map = {**tier1_map, **tier2_map}

    # For readable context display: all valued entries in key.tsv (Grades A, B, C)
    base_display = {r["unit"]: r["value"].strip() for r in key_rows if r["value"].strip()}
    # Strict confirmed neighbor set for permutation test: Grade A/B in key.tsv EXCLUDING all 103 tested units
    confirmed_ab = {
        r["unit"]: r["value"].strip()
        for r in key_rows
        if r["grade"] in ("A", "B") and r["value"].strip() and r["unit"] not in all_map
    }

    mismatches_promo = write_evidence_tsv(PROMOS_EVID_TSV, promo_rows, streams, meta, base_display, max_dispatches=3)
    mismatches_new = write_evidence_tsv(NEW_EVID_TSV, new_rows, streams, meta, base_display, max_dispatches=3)
    print(f"Wrote {os.path.basename(PROMOS_EVID_TSV)} (count mismatches vs grade_c_promotions.tsv: {len(mismatches_promo)})")
    for mm in mismatches_promo:
        print("  MISMATCH:", mm)
    print(f"Wrote {os.path.basename(NEW_EVID_TSV)} (count mismatches: {len(mismatches_new)})\n")

    # Independent held-out permutation test on the 113 disjoint CAW-WBH dispatches!
    res_promo_caw = run_perm_test(
        "HELD-OUT ON 113 CAW-WBH DISPATCHES: 73 EXISTING GRADE-C / DISPUTED-B ENTRIES (set on targets/kodst1920/texts/)",
        tier1_map,
        streams,
        confirmed_ab,
        pl_set,
    )
    print()
    res_new_caw = run_perm_test(
        "ON 113 CAW-WBH DISPATCHES: 30 NEW UNVALUED ENTRIES (in-sample discovery check)",
        tier2_map,
        streams,
        confirmed_ab,
        pl_set,
    )
    print()
    absent_18_map = {r["unit"]: r["value"] for r in new_rows if r["here"] == "-"}
    res_abs18_caw = run_perm_test(
        "ON 113 CAW-WBH DISPATCHES: 18 UNITS ABSENT FROM key.tsv (in-sample discovery check)",
        absent_18_map,
        streams,
        confirmed_ab,
        pl_set,
    )

    report = {
        "corpus": "./dispatches_113/ (113 disjoint CAW-WBH archive dispatches)",
        "overlap_with_targets_kodst1920_texts": len(overlap),
        "total_decoded_units": total_units,
        "clean_decoded_units": clean_units,
        "confirmed_ab_neighbor_units": len(confirmed_ab),
        "grade_c_promotions_count_mismatches": len(mismatches_promo),
        "seed": SEED,
        "n_trials": N_TRIALS,
        "heldout_73_existing_on_caw113": res_promo_caw,
        "insample_30_new_on_caw113": res_new_caw,
        "insample_18_absent_on_caw113": res_abs18_caw,
    }
    with open(REPORT_JSON, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"\nWrote {os.path.basename(REPORT_JSON)}")


if __name__ == "__main__":
    main()
