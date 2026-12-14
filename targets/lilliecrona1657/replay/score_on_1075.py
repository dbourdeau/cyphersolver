#!/usr/bin/env python3
"""Exact 1,075-word baseline denominator scorer for lilliecrona1657 (Wave 3 strict).

Compares on the ORIGINAL 1,075-word baseline denominator (orig/reading.txt):
  0. Baseline:                 orig/transcription.txt + orig/key.tsv
  1. File A ONLY + orig key:   File-A transcription.txt + orig/key.tsv
  2. File A ONLY + updated key: File-A transcription.txt + updated key.tsv

Also writes replay/dropped_null_words.tsv listing every baseline word dropped
as a pure null cluster with strictly non-gloss evidence (duplicate-page absence
and/or verified null-block structure).
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# Null-block structure (non-gloss structural classes in key.tsv)
NULL_CLASS = {
    1: "low null block 1-3",
    2: "low null block 1-3",
    3: "low null block 1-3",
    21: "null block 21-30",
    22: "null block 21-30",
    23: "null block 21-30",
    25: "null block 21-30",
    27: "null block 21-30",
    28: "null block 21-30",
    29: "null block 21-30",
    30: "null block 21-30",
    51: "null slot 51/53/57",
    53: "null slot 51/53/57",
    57: "null slot 51/53/57",
    109: "high null 109",
    500: "hundreds null 500/508/600/700",
    508: "hundreds null 500/508/600/700",
    600: "hundreds null 500/508/600/700",
    700: "hundreds null 500/508/600/700",
}

# Duplicate page pairs (Set 1 <-> Set 2)
DUP_RUN_PAIRS = {
    0: [18],
    18: [0],
    2: [55, 56],
    55: [2],
    56: [2],
    3: [57, 58],
    57: [3],
    58: [3],
    4: [62, 63, 64],
    62: [4],
    63: [4],
    64: [4],
    5: [65],
    65: [5],
    6: [66, 67],
    66: [6],
    67: [6],
    7: [122],
    8: [122, 123, 124, 125, 126],
    122: [7, 8],
    123: [8],
    124: [8],
    125: [8],
    126: [8],
    9: [127, 128, 129],
    127: [9],
    128: [9],
    129: [9],
    10: [130],
    11: [130, 131],
    130: [10, 11],
    131: [11],
    12: [132, 133, 134],
    132: [12],
    133: [12],
    134: [12],
    13: [135],
    135: [13],
    14: [136, 137, 138],
    136: [14],
    137: [14],
    138: [14],
}


def resolve_baseline_path(name):
    for rel in [os.path.join(HERE, f"baseline_{name}"), os.path.join(ROOT, "orig", name)]:
        if os.path.exists(rel):
            return rel
    raise FileNotFoundError(f"Could not locate baseline {name}")


def load_key(path):
    key = {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code"):
            continue
        c, v = line.split("\t")
        key[int(c)] = v
    return key


def dec_tok(tok, key, orig_mode=False):
    t = tok.strip()
    if t == "m":
        return "_" if orig_mode else "m"
    d = re.sub(r"[^0-9]", "", t)
    if not d:
        return "_"
    v = key.get(int(d))
    if v is None:
        return f"[{d}]"
    if v == "NULL":
        return ""
    return v


def tok_code(tok):
    d = re.sub(r"[^0-9]", "", tok)
    return int(d) if d else None


def load_reading(path):
    return [
        l.rstrip("\n").split("|")
        for l in open(path, encoding="utf-8")
        if l.strip() and not l.startswith("#")
    ]


def map_words_to_toks(toks, key, rd_words_str, orig_mode=False):
    pieces = [dec_tok(t, key, orig_mode=orig_mode) for t in toks]
    full = "".join(pieces)
    words = rd_words_str.split()
    joined = "".join(w.lstrip("*=") for w in words)
    assert full == joined, (full, joined)
    char_to_tok = []
    for i, piece in enumerate(pieces):
        char_to_tok.extend([i] * len(piece))
    pos = 0
    out = []
    for w in words:
        clean = w.lstrip("*=")
        L = len(clean)
        if w.startswith("="):
            pos += L
            continue
        tidxs = sorted(set(char_to_tok[pos : pos + L])) if L > 0 else []
        out.append((w, tidxs, [toks[i] for i in tidxs]))
        pos += L
    return out


# Exact word-cut for the 44 runs modified by File A (runs 0 and 144 reverted on review, 14 Dec 2026) when decoded under orig/key.tsv
# (Strict letter-for-letter check enforced below against File-A transcription + orig/key.tsv.)
FILE_A_ORIG_KEY_CUTS = {
    9: "men twert emot *eat fursten rakoci honom antonio lika som *förachtäde med honom *aldrij något communicerade",
    17: "hade *aöte afhandla *ja som *welligh",
    18: "*thi sist hade *propoäerat *a begärte han ingen conference medh *[500] migh",
    21: "at iagh ingen annan",
    48: "sig willia förbehålla *hhe *westäder *uhie påland",
    49: "*chamoniet *eleopoliai",
    52: "dem intet hafver behagat *afrågandh them hvad the",
    53: "så mycket land giöra wille",
    70: "*fäptaerren *echmielnici *e *storfurstens *gesan",
    72: "*expriss",
    73: "huadh han til *förnest *grfursten i muskou rådt hade",
    74: "som han muskoviten sålunda utan all skäl brutit hade",
    79: "*ta tartarne",
    81: "muskovitiske gesanterna *sre",
    102: "*behålla[600]",
    103: "som emellan *a weichselen",
    104: "här belägen",
    105: "at nu ingen *beewemligh tid wore",
    107: "the andre *esuknigebåden *ifrvn försten ragottski",
    108: "*utskirkade ifrån försten af moldav tracterat",
    123: "nådig",
    125: "iag *saterne",
    126: "mig *ftörs *tilbökars begifva",
    135: "*ja *trättaca tartariske chamen är sielf utij fält *a med her sextio *[1000]",
    137: "*[700] allareda kommin",
    140: "at han sit upsåt",
    143: "*tt men the hafwa denne gången lurat *kotakerne ti när the sågo *chmielninsky icke aldeles",
    146: "then cosakiske gesanten",
    171: "geligen sig öfwer många stora af ungrerna skedde *iguurier",
    183: "försten skulle separera",
    185: "han med sit folk",
    186: "stå fem mil ifrån *kammenice",
    188: "see *uä af *hud orätrådighet",
    200: "senda tilika med mig een gesandt",
    204: "wet iag intet huad the *sdg med sådan drögsmål",
    205: "ey eller huad förandring",
    210: "kriges utgång",
    214: "*oprättgde alliencen war",
    215: "der skadandes",
    216: "är *föosten rakocy af polackerne öfwerfallen worden *empllan *mtedtibot",
    217: "*wyricia wid bog uthi podolien ther *osbakerne *moldaterne",
    222: "med först i *sib gambla *feltt hade på sit yttersta",
    223: "hono",
    226: "unga hattman intet här *ähb",
}


def main():
    orig_key = load_key(resolve_baseline_path("key.tsv"))
    new_key = load_key(os.path.join(ROOT, "key.tsv"))
    orig_trans = [
        l.strip().split()
        for l in open(resolve_baseline_path("transcription.txt"), encoding="utf-8")
        if l.strip()
    ]
    new_trans = [
        l.strip().split()
        for l in open(os.path.join(ROOT, "transcription.txt"), encoding="utf-8")
        if l.strip()
    ]
    orig_rd = load_reading(resolve_baseline_path("reading.txt"))
    new_rd = load_reading(os.path.join(ROOT, "reading.txt"))

    assert len(orig_trans) == len(new_trans) == len(orig_rd) == len(new_rd) == 227

    # --- 0. Baseline counts ---
    b_tot = b_holes = 0
    for _, _, w_str in orig_rd:
        for w in w_str.split():
            if w.startswith("="):
                continue
            b_tot += 1
            if w.startswith("*"):
                b_holes += 1
    b_read = b_tot - b_holes
    assert b_tot == 1075 and b_holes == 297 and b_read == 778

    # --- 1. File A ONLY + orig/key.tsv ---
    fa_ok_tot = fa_ok_holes = 0
    fa_ok_mismatches = 0
    for i, (p, r, ow_str) in enumerate(orig_rd):
        ntoks = new_trans[i]
        dec_str = "".join(dec_tok(t, orig_key, orig_mode=False) for t in ntoks)
        w_str = FILE_A_ORIG_KEY_CUTS.get(i, ow_str)
        joined = "".join(w.lstrip("*=") for w in w_str.split())
        if joined != dec_str:
            fa_ok_mismatches += 1
            print(f"MISMATCH FA+orig_key r{i} {p}|{r}:\n  DEC: {dec_str}\n  CUT: {joined}")
        for w in w_str.split():
            if w.startswith("="):
                continue
            fa_ok_tot += 1
            if w.startswith("*"):
                fa_ok_holes += 1
    assert fa_ok_mismatches == 0, f"{fa_ok_mismatches} mismatches in File A + orig_key"
    fa_ok_read = fa_ok_tot - fa_ok_holes

    # --- 2. File A ONLY + updated key.tsv ---
    fa_nk_tot = fa_nk_holes = 0
    for i, (p, r, nw_str) in enumerate(new_rd):
        for w in nw_str.split():
            if w.startswith("="):
                continue
            fa_nk_tot += 1
            if w.startswith("*"):
                fa_nk_holes += 1
    fa_nk_read = fa_nk_tot - fa_nk_holes

    # --- 3. Dropped pure-null baseline words (for dropped_null_words.tsv) ---
    dropped_rows = []
    dropped_was_hole = 0
    dropped_was_read = 0
    for idx, (p, r, ow_str) in enumerate(orig_rd):
        otoks = orig_trans[idx]
        ntoks = new_trans[idx]
        ow_map = map_words_to_toks(otoks, orig_key, ow_str, orig_mode=True)
        for w, tidxs, orig_rtoks in ow_map:
            dec_o = "".join(dec_tok(t, new_key) for t in orig_rtoks)
            dec_n = None
            new_rtoks = orig_rtoks
            if len(otoks) == len(ntoks):
                new_rtoks = [ntoks[j] for j in tidxs]
                dec_n = "".join(dec_tok(t, new_key) for t in new_rtoks)
            if dec_o == "" or dec_n == "":
                via_fa = dec_o != "" and dec_n == ""
                used_toks = new_rtoks if via_fa else orig_rtoks
                codes = [tok_code(t) for t in used_toks]
                classes = sorted(set(NULL_CLASS.get(c, f"null {c}") for c in codes))
                ev_parts = []
                # Check duplicate-page absence (strictly non-gloss!)
                if idx in DUP_RUN_PAIRS:
                    twins = DUP_RUN_PAIRS[idx]
                    twin_labels = []
                    twin_codes = set()
                    for ti in twins:
                        tp, tr, _ = orig_rd[ti]
                        twin_labels.append(f"{tp}|{tr}")
                        for tt in new_trans[ti]:
                            tc = tok_code(tt)
                            if tc is not None:
                                twin_codes.add(tc)
                    absent_codes = [c for c in codes if c not in twin_codes]
                    if absent_codes:
                        ev_parts.append(
                            f"code(s) {','.join(map(str, absent_codes))} absent on duplicate run {'/'.join(twin_labels)}"
                        )
                    else:
                        ev_parts.append(
                            f"duplicate run {'/'.join(twin_labels)} deletes cluster without plaintext loss"
                        )
                if via_fa:
                    ev_parts.append(
                        f"File-A image-only fix ({' '.join(orig_rtoks)} -> {' '.join(new_rtoks)}) places token in null block"
                    )
                ev_parts.append("verified null-block structure: " + "; ".join(classes))
                was_hole = w.startswith("*")
                if was_hole:
                    dropped_was_hole += 1
                else:
                    dropped_was_read += 1
                dropped_rows.append(
                    {
                        "run_idx": idx,
                        "page": p,
                        "row": r,
                        "orig_word": w,
                        "orig_status": "hole" if was_hole else "read_spurious_at",
                        "orig_tokens": " ".join(orig_rtoks),
                        "file_a_tokens": " ".join(used_toks),
                        "non_gloss_evidence": " | ".join(ev_parts),
                    }
                )

    out_tsv = os.path.join(HERE, "dropped_null_words.tsv")
    with open(out_tsv, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "run_idx",
                "page",
                "row",
                "orig_word",
                "orig_status",
                "orig_tokens",
                "file_a_tokens",
                "non_gloss_evidence",
            ],
            delimiter="\t",
        )
        writer.writeheader()
        writer.writerows(dropped_rows)

    print("=== LILLIECRONA 1657 — WAVE 3 STRICT SCORING ON ORIGINAL 1,075-WORD DENOMINATOR ===")
    print(f"Baseline (orig transcription + orig key):")
    print(f"  read = {b_read} / 1,075 ({100.0 * b_read / 1075:.1f}%), holes = {b_holes}")
    print()
    print(f"(a) File A ONLY (57 image-only fixes) + orig/key.tsv:")
    print(f"  active cipher words = {fa_ok_tot} (1,075 - 1 deleted phantom #99? + 1 split 'bog uthi' - 1 merge 'emellan' = 1,074)")
    print(f"  read = {fa_ok_read} / 1,075 ({100.0 * fa_ok_read / 1075:.1f}% of original 1,075; {100.0 * fa_ok_read / fa_ok_tot:.1f}% of {fa_ok_tot} active)")
    print(f"  holes = {fa_ok_holes} (net {b_holes - fa_ok_holes:+d} holes resolved vs baseline; includes 1 unvalued [600] regression in r102 before key update)")
    print()
    print(f"(b) File A ONLY (57 image-only fixes) + updated key.tsv:")
    print(f"  active cipher words = {fa_nk_tot} (1,075 - {len(dropped_rows)} pure-null clusters - 1 phantom #99? - {1075 - fa_nk_tot - len(dropped_rows) - 1} net word merges/splits = {fa_nk_tot})")
    print(f"  read = {fa_nk_read} / 1,075 ({100.0 * fa_nk_read / 1075:.1f}% of original 1,075)")
    print(f"  read + dropped pure-null clusters = {fa_nk_read} + {len(dropped_rows)} = {fa_nk_read + len(dropped_rows)} / 1,075 ({100.0 * (fa_nk_read + len(dropped_rows)) / 1075:.1f}%)")
    print(f"  read on post-null active words = {fa_nk_read} / {fa_nk_tot} ({100.0 * fa_nk_read / fa_nk_tot:.1f}%), remaining holes = {fa_nk_holes}")
    print(f"  dropped_null_words.tsv written: {len(dropped_rows)} rows ({dropped_was_hole} baseline holes + {dropped_was_read} spurious baseline 'at' null clusters)")


if __name__ == "__main__":
    main()
