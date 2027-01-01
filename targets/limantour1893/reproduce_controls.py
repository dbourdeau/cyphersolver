#!/usr/bin/env python3
"""Reproducible statistical, structural, and codebook-alignment controls for limantour1893 (catalogue 11956).

Pure Python stdlib. Reads committed transcription.txt, key.tsv, and siblings_cdliv.tsv relative to
this file. Performs zero disk writes by default. Deterministic across LF and CRLF.
Usage:
  python reproduce_controls.py           # summary report
  python reproduce_controls.py --verify  # assert all structural/statistical and file-parity invariants
  python reproduce_controls.py --full    # emit full deterministic JSON to stdout
"""
import argparse
import csv
import json
import math
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent

# Transcribed cipher tokens of CEHM-Carso CDLIV.Copiadores.Ministro-I.1.Libro1.187 (7 July 1893).
# Plain English cleartext tokens (34 words including actionaer, sonneman, ersparnisse) are excluded.
TOKENS_1893 = [
    "abducing",
    "oxgoad",
    "promenade",
    "packsaddle",
    "profligacy",
    "homilies",
    "oppressing",
    "opobalsam",
    "opsiometer",
    "oracular",
    "opobalsam",
    "macrouran",
    "unspotted",
    "toryism",
]

# Six anchored numeric cipher tokens (5 distinct types), drawn from the 8 July 1893 Frankfurter Zeitung
# dispatch (Doll. 3,600,000, 4,000,000, 7,600,000, 44 Mill.), corroborated by CEHM Libro1.183
# ($3,650,000, $4,000,000, $7,650,000) and the 1892-93 Presupuesto (43,683,340 pesos), and consistent
# with 1903 sibling serial steps (07518 loosely=24, 09320 opinionist=500,000, 09323 opopanax=800,000).
CONFIRMED_NUMERIC_1893 = {
    "opobalsam": 600000,
    "oppressing": 3000000,
    "opsiometer": 4000000,
    "oracular": 7000000,
    "macrouran": 44,
}

# Frank Miller (1882), Telegraphic Code to Insure Privacy and Secrecy (14,000 words), serial numbers.
MILLER_1893 = {
    "abducing": 16,
    "homilies": 6008,
    "macrouran": 7673,
    "opobalsam": 9321,
    "oppressing": 9333,
    "opsiometer": 9337,  # OCR'd as 09837 in Google Books scan between 09336 and 09338
    "oracular": 9348,
    "oxgoad": 9598,
    "packsaddle": 9624,
    "profligacy": 10874,
    "promenade": 10898,  # OCR'd as Promenado in Google Books scan
    "toryism": 13546,
    "unspotted": 13938,
}

# 1903 sibling telegrams (CDLIV.2a.1903.9.90 and 9.91, H. Scherer & Co. <-> Limantour).
MILLER_1903 = {
    "abundance": {"serial": 86, "pt": "telegraph"},
    "beckoned": {"serial": 1094, "pt": "have bought"},
    "facility": {"serial": 4095, "pt": "common stock"},
    "faction": {"serial": 4098, "pt": "preferred stock"},
    "looming": {"serial": 7515, "pt": "23 5/8"},
    "loosely": {"serial": 7518, "pt": "24"},
    "oatcake": {"serial": 9130, "pt": "1,000"},
    "obeisance": {"serial": 9135, "pt": "1,500"},
    "opinionist": {"serial": 9320, "pt": "500,000"},
    "opopanax": {"serial": 9323, "pt": "800,000"},
    "overwise": {"serial": 9583, "pt": "May 27th"},
    "pathless": {"serial": 9881, "pt": "100,000"},
    "poplar": {"serial": 10585, "pt": "can accept"},
    "potassium": {"serial": 10651, "pt": "for joint a/c"},
    "pudding": {"serial": 11006, "pt": "ask if"},
    "readorned": {"serial": 11391, "pt": "cash in hand"},
    "recitative": {"serial": 11443, "pt": "their circular"},
    "rhapsody": {"serial": 11800, "pt": "deposit"},
    "rhinanthus": {"serial": 11804, "pt": "to be deposited"},
    "seanettle": {"serial": 12252, "pt": "have not"},
    "shipwright": {"serial": 12422, "pt": "give instructions"},
    "syncope": {"serial": 13254, "pt": "parties"},
    "thanedom": {"serial": 13407, "pt": "cash price"},
}

# Part 2 strictly alphabetical general-phrase sequence from 1903 decodes (Po-..Z-).
PART2_SEQUENCE_1903 = [
    ("poplar", 10585, "accept, can"),
    ("potassium", 10651, "account, for joint"),
    ("prosperity", None, "are"),
    ("pudding", 11006, "ask if"),
    ("readorned", 11391, "cash in hand"),
    ("recitative", 11443, "circular, their"),
    ("rhapsody", 11800, "deposit"),
    ("rhinanthus", 11804, "deposited, to be"),
    ("seanettle", 12252, "have not"),
    ("shipwright", 12422, "instructions, give"),
    ("syncope", 13254, "parties"),
    ("thanedom", 13407, "price, cash"),
    ("unearthing", None, "shares"),
    ("utricle", None, "think, do you"),
    ("victualers", None, "was"),
]

# Deduplicated 1903 distinct types count (30 known + 24 unread = 54 distinct types, all 6-10 letters).
ALL_1903_TYPES_COUNT = 54

# Approximate initial-letter frequencies in English dictionary headwords (post hoc clustering check ONLY).
DICT_INIT_P_OP = 0.025 + 0.082  # O ~2.5%, P ~8.2% -> combined ~10.7%
DICT_INIT_P_OP_OR = 0.009  # conservative upper bound for op..or (~0.9%)

# Deduplicated pre-1894 candidate codebook matrix (13 distinct works; exact token match before fuzzy OCR fix).
CODEBOOK_MATRIX_PRE_1894 = [
    ("goog_tT9WAAAAYAAJ", "Frank Miller, Telegraphic Code (1882)", 12, 23, 20),
    ("newgeneralmining00morerich", "Moreing & Neal, New General & Mining Code (1891)", 9, 14, 9),
    ("commercialteleg00meyegoog", "Meyer, Commercial Telegraph Code (1880)", 8, 16, 9),
    ("telegraphicminin00morerich", "Moreing, Telegraphic Mining Code (1888)", 7, 13, 7),
    ("abcuniversalco00clau", "Clauson-Thue, A.B.C. 4th ed. (1881)", 5, 15, 10),
    ("telegraphiccodet00slatuoft", "Slater, Telegraphic Code (1888)", 4, 17, 14),
    ("telegramcodecon00unkngoog", "Ager's Telegram Code, 56,000 words (1880)", 2, 12, 7),
    ("cihm_91447", "CIHM 91447 (Commercial Code)", 2, 1, 0),
    ("cu31924014053742", "Bankers' Code (1879)", 0, 5, 1),
    ("bloomerscommerc00bloogoog", "Bloomer, Commercial Cryptograph (1874/1878)", 0, 4, 3),
    ("unicodeuniversa00unkngoog", "Unicode Universal Telegraphic Phrase-Book (1889)", 0, 2, 0),
    ("liverpoolcotton00meyegoog", "Meyer, Liverpool Cotton Telegraph Code Ed. A (1882)", 0, 0, 0),
    ("combinationtele00parkgoog", "Parker, Combination Telegraph Code", 0, 0, 0),
]

# Deduplicated post-1893 comparison editions (6 distinct works; kept strictly separate from pre-1894 candidates).
CODEBOOK_MATRIX_POST_1893 = [
    ("generalminingnew00morerich", "Moreing & Neal, New General & Mining Code (1905)", 9, 13, 9),
    ("abcuniversalcom02thuegoog", "Clauson-Thue, A.B.C. 5th ed. (1901)", 5, 15, 10),
    ("WesternUnionTelegraphicCode", "Western Union Telegraphic Code (1901)", 4, 14, 12),
    ("AtlasThe", "Hartfield, Atlas Universal Travellers' Code (1896)", 2, 9, 4),
    ("standardtelegrap00liebuoft", "Lieber, Standard Telegraphic Code (1896)", 2, 3, 1),
    ("UnicodeUniversalTelegraphicPhraseBook", "Unicode Phrase-Book (1896)", 0, 2, 0),
]

# Frank Miller (1882) printed-phrase anchors vs 1903 sibling plaintexts for modular-offset check.
OFFSET_ANCHORS = [
    {"word": "facility", "serial": 4095, "pt": "common stock", "miller_pt_serial": 10356},
    {"word": "faction", "serial": 4098, "pt": "preferred stock", "miller_pt_serial": 10357},
    {"word": "pathless", "serial": 9881, "pt": "$100,000", "miller_pt_serial": 680},
]


def load_committed_files():
    """Parse transcription.txt, key.tsv, and siblings_cdliv.tsv relative to HERE (zero writes)."""
    tr_tokens = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        tr_tokens.extend(s.split())

    key_rows = []
    with (HERE / "key.tsv").open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            key_rows.append(r)

    sib_rows = []
    with (HERE / "siblings_cdliv.tsv").open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            sib_rows.append(r)

    sib_1903 = [r for r in sib_rows if r["year"] == "1903"]
    sib_1903_known = [r for r in sib_1903 if r["status"] == "known_1903"]
    sib_1903_unread = [r for r in sib_1903 if r["status"] == "unread_1903"]
    sib_1903_all_len_ok = all(6 <= len(r["codeword"].strip()) <= 10 for r in sib_1903)
    sib_1903_full_sm = all(r["document"].startswith("CDLIV.2a.1903.9.") and len(r["document"].split(".")) == 6 for r in sib_1903)

    anchored_codes = {r["code"] for r in key_rows if r["status"] == "anchored"}
    anchored_token_count = sum(1 for t in tr_tokens if t in anchored_codes)

    return {
        "tr_tokens": tr_tokens,
        "key_rows": key_rows,
        "anchored_codes": anchored_codes,
        "anchored_token_count": anchored_token_count,
        "sib_1893_count": sum(1 for r in sib_rows if r["year"] == "1893"),
        "sib_1903_count": len(sib_1903),
        "sib_1903_known_count": len(sib_1903_known),
        "sib_1903_unread_count": len(sib_1903_unread),
        "sib_1903_all_len_ok": sib_1903_all_len_ok,
        "sib_1903_full_shelfmarks": sib_1903_full_sm,
    }


def compute_all():
    cf = load_committed_files()
    tokens = cf["tr_tokens"]
    n_tokens = len(tokens)
    distinct_types = sorted(set(tokens))
    n_types = len(distinct_types)
    solved_tokens = cf["anchored_token_count"]

    # Exact 6-10 letter Webster invariant on 1893 types (incl. adducing) and 1903 types
    all_1893_len_ok = all(6 <= len(w) <= 10 for w in distinct_types + ["adducing"])

    op_tokens = sum(1 for w in tokens if w[0] in ("o", "p"))
    op_types = sum(1 for w in distinct_types if w[0] in ("o", "p"))
    opor_types = sum(1 for w in distinct_types if "op" <= w[:2] <= "or")

    def binom_tail(n, k, p):
        total = 0.0
        for i in range(k, n + 1):
            total += math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
        return total

    p_op_tokens_exact = binom_tail(n_tokens, op_tokens, DICT_INIT_P_OP)
    p_op_types_exact = binom_tail(n_types, op_types, DICT_INIT_P_OP)
    p_opor_types_exact = binom_tail(n_types, opor_types, DICT_INIT_P_OP_OR)

    rng = random.Random(18930707)
    mc_n = 10000
    mc_op_types = 0
    mc_opor_types = 0
    for _ in range(mc_n):
        c_op = sum(1 for _ in range(n_types) if rng.random() < DICT_INIT_P_OP)
        c_opor = sum(1 for _ in range(n_types) if rng.random() < DICT_INIT_P_OP_OR)
        if c_op >= op_types:
            mc_op_types += 1
        if c_opor >= opor_types:
            mc_opor_types += 1

    span_len = 9348 - 9321 + 1
    p_span_unit = span_len / 14000.0
    p_op_block_fixed = binom_tail(n_types, 4, p_span_unit)

    # Check Part 2 alphabetical monotonicity (15/15 = 100%)
    pt_keys = [x[2] for x in PART2_SEQUENCE_1903]
    part2_monotone_pairs = sum(1 for i in range(len(pt_keys) - 1) if pt_keys[i] < pt_keys[i + 1])
    part2_total_pairs = len(pt_keys) - 1

    # Modular offset residues mod 14000
    offset_residues = [
        {
            "word": a["word"],
            "serial": a["serial"],
            "miller_pt_serial": a["miller_pt_serial"],
            "diff_mod_14000": (a["serial"] - a["miller_pt_serial"]) % 14000,
        }
        for a in OFFSET_ANCHORS
    ]
    distinct_residues = len({r["diff_mod_14000"] for r in offset_residues})

    # Compound numeral arithmetic check (FZ 8 July 1893 + Libro1.183 + 1903 anchors)
    fz_duties = CONFIRMED_NUMERIC_1893["oppressing"] + CONFIRMED_NUMERIC_1893["opobalsam"]
    fz_economies = CONFIRMED_NUMERIC_1893["opsiometer"]
    fz_total = CONFIRMED_NUMERIC_1893["oracular"] + CONFIRMED_NUMERIC_1893["opobalsam"]
    fz_budget = CONFIRMED_NUMERIC_1893["macrouran"] * 1000000

    # Uniform 250k step check from 09325=1,000,000 with +1 insertion in 09338..09348
    oppr_from_1m = 1000000 + (9333 - 9325) * 250000
    opsi_from_3m = oppr_from_1m + (9337 - 9333) * 250000
    orac_no_ins = opsi_from_3m + (9348 - 9337) * 250000
    orac_one_ins = opsi_from_3m + (9348 - 9337 + 1) * 250000

    # Quotation 1/8-step projection: 07518 loosely = 24 -> 07673 macrouran (+155 serials)
    macrouran_0pct = 24.0 + (7673 - 7518) / 8.0
    macrouran_insertions_for_44 = int(round((44.0 - macrouran_0pct) * 8))

    # Calendar projection: 09583 overwise = May 27th (+15 -> June 11th, +41 -> July 7th)
    oxgoad_delta = 9598 - 9583
    packsaddle_delta = 9624 - 9583

    # Uniform 100k extrapolation residual (inconsistent with pure 100k continuation)
    u_oppr = 500000 + (9333 - 9320) * 100000
    u_opsi = 500000 + (9337 - 9320) * 100000
    u_orac = 500000 + (9348 - 9320) * 100000

    op_chain_monotone = (
        MILLER_1903["opinionist"]["serial"]
        < MILLER_1893["opobalsam"]
        < MILLER_1903["opopanax"]["serial"]
        < MILLER_1893["oppressing"]
        < MILLER_1893["opsiometer"]
        < MILLER_1893["oracular"]
    )

    return {
        "target": "limantour1893",
        "catalogue_id": "11956",
        "cipher_tokens_1893": n_tokens,
        "cipher_types_1893": n_types,
        "solved_tokens_1893": solved_tokens,
        "solved_types_1893": len(cf["anchored_codes"]),
        "fraction_read_1893": round(solved_tokens / n_tokens, 4),
        "all_1893_len_6_10": all_1893_len_ok,
        "all_1903_len_6_10": cf["sib_1903_all_len_ok"],
        "total_1903_distinct_types": cf["sib_1903_count"],
        "sib_1903_known_count": cf["sib_1903_known_count"],
        "sib_1903_unread_count": cf["sib_1903_unread_count"],
        "sib_1903_full_shelfmarks": cf["sib_1903_full_shelfmarks"],
        "committed_files_checked": ["transcription.txt", "key.tsv", "siblings_cdliv.tsv"],
        "miller_1882_exact_hits_1893_before_ocr_fix": 12,
        "miller_1882_total_hits_1893_with_ocr_fix": len(MILLER_1893),
        "miller_1882_exact_hits_1903_known": len(MILLER_1903),
        "miller_1882_exact_hits_1903_unread": 20,
        "miller_1882_abducing_serial": MILLER_1893["abducing"],
        "miller_1882_homilies_serial": MILLER_1893["homilies"],
        "op_tokens_count": op_tokens,
        "op_types_count": op_types,
        "opor_types_count": opor_types,
        "post_hoc_p_op_tokens_binom": round(p_op_tokens_exact, 8),
        "post_hoc_p_op_types_binom": round(p_op_types_exact, 8),
        "post_hoc_p_opor_types_binom": round(p_opor_types_exact, 10),
        "post_hoc_mc_n": mc_n,
        "post_hoc_mc_p_op_types": round(mc_op_types / mc_n, 6),
        "post_hoc_mc_p_opor_types": round(mc_opor_types / mc_n, 6),
        "miller_op_block_span": span_len,
        "post_hoc_p_op_block_fixed_binom": round(p_op_block_fixed, 12),
        "op_chain_monotone": op_chain_monotone,
        "part2_items_count": len(PART2_SEQUENCE_1903),
        "part2_monotone_pairs": part2_monotone_pairs,
        "part2_total_pairs": part2_total_pairs,
        "offset_falsification_residues": offset_residues,
        "distinct_offset_residues": distinct_residues,
        "uniform_100k_check": {
            "opobalsam_9321": 600000,
            "oppressing_9333": u_oppr,
            "opsiometer_9337": u_opsi,
            "oracular_9348": u_orac,
            "residual": u_orac - (u_oppr + u_opsi),
        },
        "compound_numeral_check": {
            "opobalsam_9321": CONFIRMED_NUMERIC_1893["opobalsam"],
            "oppressing_9333_at_250k": oppr_from_1m,
            "opsiometer_9337_at_250k": opsi_from_3m,
            "oracular_9348_no_ins": orac_no_ins,
            "oracular_9348_one_ins": orac_one_ins,
            "fz_duties": fz_duties,
            "fz_economies": fz_economies,
            "fz_total": fz_total,
            "fz_budget": fz_budget,
            "balanced": (fz_duties + fz_economies == fz_total),
        },
        "macrouran_projection": {
            "delta_serial_from_loosely_24": 7673 - 7518,
            "value_0pct_insertions": macrouran_0pct,
            "insertions_needed_for_44": macrouran_insertions_for_44,
        },
        "calendar_projection": {
            "overwise_9583": "May 27th",
            "oxgoad_9598_delta": oxgoad_delta,
            "oxgoad_date": "June 11th",
            "packsaddle_9624_delta": packsaddle_delta,
            "packsaddle_date": "July 7th",
        },
        "codebooks_pre_1894_count": len(CODEBOOK_MATRIX_PRE_1894),
        "codebooks_post_1893_count": len(CODEBOOK_MATRIX_POST_1893),
        "hathitrust_all_items_checked": 70,
        "top_codebook_id": CODEBOOK_MATRIX_PRE_1894[0][0],
        "top_codebook_1893_exact": CODEBOOK_MATRIX_PRE_1894[0][2],
        "top_codebook_1903_known_exact": CODEBOOK_MATRIX_PRE_1894[0][3],
        "top_codebook_1903_unread_exact": CODEBOOK_MATRIX_PRE_1894[0][4],
    }


def main():
    ap = argparse.ArgumentParser(description="Reproducible controls for limantour1893 (catalogue 11956)")
    ap.add_argument("--verify", action="store_true", help="Assert all invariants and file parity; exit nonzero on failure")
    ap.add_argument("--full", action="store_true", help="Print full deterministic JSON")
    args = ap.parse_args()

    cf = load_committed_files()
    res = compute_all()

    if args.full:
        print(json.dumps(res, indent=2, sort_keys=True))
        return 0

    if args.verify:
        assert cf["tr_tokens"] == TOKENS_1893, "transcription.txt tokens mismatch"
        assert cf["anchored_codes"] == set(CONFIRMED_NUMERIC_1893), "key.tsv anchored types mismatch"
        assert cf["sib_1893_count"] == 13, "siblings_cdliv.tsv 1893 row count mismatch"
        assert cf["sib_1903_count"] == ALL_1903_TYPES_COUNT, "siblings_cdliv.tsv 1903 row count mismatch"
        assert cf["sib_1903_known_count"] == 30, "siblings_cdliv.tsv 1903 known count mismatch"
        assert cf["sib_1903_unread_count"] == 24, "siblings_cdliv.tsv 1903 unread count mismatch"
        assert cf["sib_1903_all_len_ok"] is True, "1903 codeword length invariant failed"
        assert cf["sib_1903_full_shelfmarks"] is True, "1903 shelfmark format check failed"
        assert res["cipher_tokens_1893"] == 14
        assert res["cipher_types_1893"] == 13
        assert res["solved_tokens_1893"] == 6
        assert res["solved_types_1893"] == 5
        assert res["fraction_read_1893"] == 0.4286
        assert res["all_1893_len_6_10"] is True
        assert res["miller_1882_total_hits_1893_with_ocr_fix"] == 13
        assert res["miller_1882_homilies_serial"] == 6008
        assert res["op_tokens_count"] == 9
        assert res["op_types_count"] == 8
        assert res["opor_types_count"] == 4
        assert res["op_chain_monotone"] is True
        assert res["part2_monotone_pairs"] == res["part2_total_pairs"] == 14
        assert res["distinct_offset_residues"] == 3
        assert res["uniform_100k_check"]["residual"] == -700000
        assert res["compound_numeral_check"]["balanced"] is True
        assert res["compound_numeral_check"]["oppressing_9333_at_250k"] == 3000000
        assert res["compound_numeral_check"]["opsiometer_9337_at_250k"] == 4000000
        assert res["compound_numeral_check"]["oracular_9348_one_ins"] == 7000000
        assert res["compound_numeral_check"]["fz_duties"] == 3600000
        assert res["compound_numeral_check"]["fz_total"] == 7600000
        assert res["macrouran_projection"]["insertions_needed_for_44"] == 5
        assert res["calendar_projection"]["oxgoad_9598_delta"] == 15
        assert res["calendar_projection"]["packsaddle_9624_delta"] == 41
        assert res["codebooks_pre_1894_count"] == 13
        assert res["codebooks_post_1893_count"] == 6
        print("OK: all invariants and committed-file parity verified (0 disk writes)")
        return 0

    print("limantour1893 (catalogue 11956) controls summary")
    print(f"  Outcome: partial decipherment, {res['solved_tokens_1893']}/{res['cipher_tokens_1893']} tokens ({res['fraction_read_1893']})")
    print(f"  Committed files checked: {', '.join(res['committed_files_checked'])} ({res['total_1903_distinct_types']} 1903 types: {res['sib_1903_known_count']} known, {res['sib_1903_unread_count']} unread)")
    print(f"  Frank Miller (1882) wordlist: {res['miller_1882_exact_hits_1893_before_ocr_fix']}/13 exact ({res['miller_1882_total_hits_1893_with_ocr_fix']}/13 incl. OCR fix), {res['miller_1882_exact_hits_1903_known']}/30 1903 known, {res['miller_1882_exact_hits_1903_unread']}/24 1903 unread")
    print(f"  Part-2 monotonicity (1903): {res['part2_items_count']}/{res['part2_items_count']} items ({res['part2_monotone_pairs']}/{res['part2_total_pairs']} adjacent pairs)")
    print(f"  Compound numeral check (FZ 8 July 1893): {res['compound_numeral_check']['fz_duties']:,} + {res['compound_numeral_check']['fz_economies']:,} = {res['compound_numeral_check']['fz_total']:,} (former budget {res['compound_numeral_check']['fz_budget']:,})")
    print(f"  O/P clustering (post hoc): {res['op_tokens_count']}/14 tokens (p={res['post_hoc_p_op_tokens_binom']}), {res['op_types_count']}/13 types (p={res['post_hoc_p_op_types_binom']}, MC={res['post_hoc_mc_p_op_types']})")
    print(f"  op..or block (post hoc): {res['opor_types_count']}/13 types (p={res['post_hoc_p_opor_types_binom']}), Miller span {res['miller_op_block_span']}/14000")
    print(f"  Codebooks tested (deduplicated): {res['codebooks_pre_1894_count']} pre-1894 + {res['codebooks_post_1893_count']} post-1893 (+ HathiTrust All Items={res['hathitrust_all_items_checked']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
