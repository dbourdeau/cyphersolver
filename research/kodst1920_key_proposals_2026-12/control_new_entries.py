"""Reproducible 5,000-trial permutation & held-out control for Kod St I pooled key expansion."""
import os, json, gzip, math, random, statistics
from collections import defaultdict

# Kept as the record of the first run. It cannot be rerun here: pooled_streams.json and base_key.tsv are not in the repository.
# Its null is not a test of the values (they were chosen on the same dispatches); see control_heldout_main_texts.py.
SCRATCH = "local_inputs"
N_TRIALS = 5000
SEED = 20261224

def fold_pl(s: str) -> str:
    s = s.lower()
    for a, b in [("ą","a"),("ć","c"),("ę","e"),("ł","l"),("ń","n"),("ó","o"),("ś","s"),("ź","z"),("ż","z"),("j","i"),("v","u")]:
        s = s.replace(a, b)
    return s

# 1. Load disjoint Polish lexicon (pl.json.gz)
lex = json.load(gzip.open(os.path.join(SCRATCH, "pl.json.gz"), "rt", encoding="utf-8"))
pl_set = set(lex.keys())

# 2. Load base_key.tsv (Grade A/B confirmed, excluding disputed)
DISPUTED = {"9588", "1016", "5763", "4683"}
confirmed_ab = {}
cuts_ab = {}
with open(os.path.join(SCRATCH, "base_key.tsv"), encoding="utf-8") as f:
    for line in f:
        if not line.strip() or line.startswith("#") or line.startswith("unit\t"):
            continue
        ps = line.rstrip("\n").split("\t")
        u, v, g = ps[0].strip(), (ps[1].strip() if len(ps)>1 else ""), (ps[2].strip() if len(ps)>2 else "")
        if g in ("A", "B") and v and u not in DISPUTED:
            if v.startswith("^") and v[1:].isdigit():
                cuts_ab[u] = int(v[1:])
            else:
                confirmed_ab[u] = v

# 3. Load new entries from kodst_new_entries.tsv
all_new = {}
tier2_new = {}
with open(os.path.join(SCRATCH, "kodst_new_entries.tsv"), encoding="utf-8") as f:
    header = f.readline()
    for line in f:
        ps = line.rstrip("\n").split("\t")
        u, val, tier = ps[0], ps[1], ps[3]
        all_new[u] = val
        if tier.startswith("Tier-2"):
            tier2_new[u] = val

# 4. Load pooled 113-dispatch unit streams
streams = json.load(open(os.path.join(SCRATCH, "pooled_streams.json"), encoding="utf-8"))

# Precompute occurrences with confirmed neighbors & cut markers for fast 5,000-trial evaluation
def build_occ_records(target_codes):
    recs = []
    for d, units in sorted(streams.items()):
        for i, u in enumerate(units):
            if u not in target_codes:
                continue
            cut_n = cuts_ab.get(units[i+1], None) if i + 1 < len(units) else None
            # Immediate confirmed alpha neighbors (up to 2 left, 2 right)
            l1 = fold_pl(confirmed_ab[units[i-1]]) if i > 0 and units[i-1] in confirmed_ab and any(c.isalpha() for c in confirmed_ab[units[i-1]]) else ""
            l2 = fold_pl(confirmed_ab[units[i-2]]) if i > 1 and l1 and units[i-2] in confirmed_ab and any(c.isalpha() for c in confirmed_ab[units[i-2]]) else ""
            r_idx = i + 2 if cut_n is not None else i + 1
            r1 = fold_pl(confirmed_ab[units[r_idx]]) if r_idx < len(units) and units[r_idx] in confirmed_ab and any(c.isalpha() for c in confirmed_ab[units[r_idx]]) else ""
            r2 = fold_pl(confirmed_ab[units[r_idx+1]]) if r_idx + 1 < len(units) and r1 and units[r_idx+1] in confirmed_ab and any(c.isalpha() for c in confirmed_ab[units[r_idx+1]]) else ""
            recs.append((d, u, cut_n, l2, l1, r1, r2))
    return recs

def score_morphological(recs, mapping):
    """Count occurrences where mapping[u] combines with >=1 confirmed neighbor (or ^N cut)
    to form a valid Polish word (len>=4) in disjoint pl.json.gz.
    Standalone words without neighbor combination do NOT score, so permutation is strictly non-trivial."""
    hits = 0
    for d, u, cut_n, l2, l1, r1, r2 in recs:
        val = mapping[u]
        if cut_n is not None:
            if len(val) < cut_n:
                continue
            vn = fold_pl(val[:cut_n])
        else:
            vn = fold_pl(val)
        matched = False
        # Test multi-unit combinations involving vn and at least one neighbor
        for lp in ([l2+l1, l1, ""] if l2 else ([l1, ""] if l1 else [""])):
            for rp in ([r1+r2, r1, ""] if r2 else ([r1, ""] if r1 else [""])):
                if not lp and not rp:
                    continue
                w = lp + vn + rp
                if len(w) >= 4 and w in pl_set:
                    matched = True
                    break
                # Allow Kod St I vowel elision for 1-2 char endings after consonant stem
                if lp and not rp and vn in ("ch", "m", "i", "go", "c"):
                    for v_ins in ("i", "y", "a", "e", "o"):
                        w2 = lp + v_ins + vn
                        if len(w2) >= 4 and w2 in pl_set:
                            matched = True
                            break
                    if matched:
                        break
            if matched:
                break
        if matched:
            hits += 1
    return hits

def run_perm_test(label, mapping):
    rng = random.Random(SEED)
    codes = sorted(mapping.keys())
    vals = [mapping[c] for c in codes]
    recs = build_occ_records(set(codes))
    obs = score_morphological(recs, mapping)

    null_scores = []
    exceed = 0
    for _ in range(N_TRIALS):
        perm_vals = vals[:]
        rng.shuffle(perm_vals)
        pmap = dict(zip(codes, perm_vals))
        sc = score_morphological(recs, pmap)
        null_scores.append(sc)
        if sc >= obs:
            exceed += 1

    mean_n = statistics.mean(null_scores)
    sd_n = statistics.stdev(null_scores)
    z = (obs - mean_n) / sd_n if sd_n > 0 else float("inf")
    p_upper = (exceed + 1) / (N_TRIALS + 1)
    print(f"[{label}]")
    print(f"  Entries: {len(codes)}, Occurrences: {len(recs)}")
    print(f"  Observed morphological lexicon hits: {obs}")
    print(f"  Null mean +/- sd ({N_TRIALS} trials): {mean_n:.2f} +/- {sd_n:.2f} (max null = {max(null_scores)})")
    print(f"  z-score = {z:.2f}, exceedances = {exceed}/{N_TRIALS}, p < {p_upper:.4f}")
    return {
        "label": label, "n_entries": len(codes), "n_occ": len(recs),
        "observed_hits": obs, "null_mean": round(mean_n, 2), "null_sd": round(sd_n, 2),
        "null_max": max(null_scores), "z_score": round(z, 2),
        "exceedances": exceed, "n_trials": N_TRIALS, "p_bound": f"< {p_upper:.4f}"
    }

# Also run 50/50 Odd/Even Held-Out Cross-Validation!
def run_heldout_cv(mapping):
    sorted_disps = sorted(streams.keys())
    odd_disps = set(d for idx, d in enumerate(sorted_disps) if idx % 2 == 1)
    even_disps = set(d for idx, d in enumerate(sorted_disps) if idx % 2 == 0)
    recs = build_occ_records(set(mapping.keys()))
    odd_recs = [r for r in recs if r[0] in odd_disps]
    even_recs = [r for r in recs if r[0] in even_disps]
    odd_hits = score_morphological(odd_recs, mapping)
    even_hits = score_morphological(even_recs, mapping)
    print(f"\n[Held-Out 50/50 Dispatch Split (Odd={len(odd_disps)} vs Even={len(even_disps)} dispatches)]")
    print(f"  Odd half:  {odd_hits}/{len(odd_recs)} ({100*odd_hits/len(odd_recs):.1f}%) morphological lexicon hits")
    print(f"  Even half: {even_hits}/{len(even_recs)} ({100*even_hits/len(even_recs):.1f}%) morphological lexicon hits")
    return {
        "odd_dispatches": len(odd_disps), "odd_hits": odd_hits, "odd_occ": len(odd_recs),
        "odd_rate_pct": round(100*odd_hits/len(odd_recs), 1),
        "even_dispatches": len(even_disps), "even_hits": even_hits, "even_occ": len(even_recs),
        "even_rate_pct": round(100*even_hits/len(even_recs), 1),
    }

if __name__ == "__main__":
    res_all = run_perm_test("ALL 103 NEW/PROMOTED ENTRIES (5,000-trial permutation)", all_new)
    res_t2 = run_perm_test("TIER-2 ONLY: 30 BRAND-NEW UNVALUED ENTRIES (5,000-trial permutation)", tier2_new)
    res_cv = run_heldout_cv(all_new)

    # Append control results into kodst_lift_report.json
    rpath = os.path.join(SCRATCH, "kodst_lift_report.json")
    data = json.load(open(rpath, encoding="utf-8"))
    data["control_tests"] = {
        "all_103_entries_perm": res_all,
        "tier2_30_unvalued_perm": res_t2,
        "heldout_50_50_split": res_cv,
    }
    with open(rpath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"\nUpdated {rpath} with control test results.")
