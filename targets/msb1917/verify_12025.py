#!/usr/bin/env python3
"""
Verification & reproducible decryption script for Cyphersolver #12025
(Minensonderkommando Bulgarien, Jan-Apr 1917, 6 messages, 123 tokens).

Cipher: Imperial German Diplomatic Code 2500 (no superencipherment),
a double-numbered, repaginated (scheme #3, block shift 2) variant of Code 18470.

Post-audit strict edition:
  - Enforces deterministic shift_25_to_18() consistency across all 85 mapped entries.
  - Excludes false-friend telegraph garbles (09470, 41919) and original 1-digit garble
    (14178 -> 17178) from CONFIRMED.
  - Separates empty-block plaintext identifications (03433, 16005) from intra-block
    alphabetical bracketing (respecting Code 18470's 10-entry block shuffle structure).
  - Corrects 01351 (18470:17781) to 'roc / rock(s)' (since 17762 = 'ro').
  - Computes and asserts both strict standard coverage and conservative raw-transcript floor.

Only vocabulary items appearing in #12025 (with individual ww1ciphers.com
message URLs) are referenced; no bulk codebook tables are redistributed.
"""
import json
import os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))

# Verified date corrections from NARA manuscript images
DATE_CORRECTIONS = {
    "nara242-107": "9 Januar 1917 (transcript erroneously lists 31 January 1917)",
}

# Strictly verified 7 manuscript reading/restoration corrections (14178 moved to GARBLE_CORR)
MANUSCRIPT_CORRECTIONS = {
    ("nara242-104", "5805"): ("15805", "f377 HD: faded margin / scribal omission restoration [1]5805 (Dedeagatsch)"),
    ("nara242-104", "1507?"): ("15075", "f377 HD: '5075' crossed out and rewritten as '15075' (keineswegs); matches f364 'auf keinen Fall'"),
    ("nara242-105", "10436?"): ("10925", "f384 HD: faint digits compatible with 10925 (kap), confirmed with f362 plaintext 'Kap Fener'"),
    ("nara242-105", "36713?"): ("26713", "f384 HD: distinctive wavy base stroke of '2' -> 26713 (fen), confirmed with f362 'Kap Fener'"),
    ("nara242-105", "35423"): ("30423", "f384 HD: oval '0' with faint top (lacks '5' top flag) -> 30423 (eine); matches f362 '1/2 sm'"),
    ("nara242-105", "21842"): ("21892", "f384 HD: clear closed-loop '9' misread as '4' -> 21892 (halb ::); matches f362 '1/2 sm'"),
    ("nara242-105", "26721"): ("26729", "f384 HD: final stroke descends below baseline like '9' in 1259 -> 26729 (festgestellt ::); matches f362"),
}

# Intra-block alphabetical bracketing (Code 18470 is sorted strictly WITHIN each 10-entry block;
# blocks 00-09 .. 90-99 are permuted per page, so cross-block inequalities are never used).
BRACKETED_RECONSTRUCTIONS = {
    "02776": ("Abgang", "18470:04456", "Intra-block unique slot (04450..59): 04455=abgabe -n < 04456 < 04457=abge"),
    "36202": ("U", "18470:09532", "Intra-block (09530..39): 09530=tzki < 09532 < 09533=u, 09535=U.; 'Minen U/20'"),
    "26696": ("E", "18470:30276", "Intra-block (30270..79): 30275=dz < 30276 < 30277=e; German naval E-Minen (EMA)"),
    "35006": ("Minute -n", "18470:09936", "Intra-block (09930..39): 09934=minus < 09936 < 09939=mir; corroborated by f362 '40.55 / 25.15'"),
    "01351": ("roc / rock(s)", "18470:17781", "Intra-block (17780..89): 17780=röchel (ö=o) < 17781 < 17783=rod (nb: 17762='ro'); matches f362 'Apostoli Rocks'"),
    "42025": ("lef", "18470:11005", "Intra-block lower bound (11000..09): 11003=leer < 11005 (next sorted block 11081=Legation); corroborated by idx_267 #109 'Lefteros Bucht'"),
    "31530": ("stol", "18470:21510", "Intra-block upper bound (21510..19): 21510 < 21511=stollen (prev sorted block 21536=stoffe); corroborated by f362 '[Apo]-stol-i Rocks'"),
    "19451": ("Trümmer", "18470:19581", "Intra-block upper bound (19580..89): 19581 < 19583=trunk (prev sorted block 19566=trug; ü=u); corroborated verbatim by f364/f377 'Trümmer'"),
    "43608": ("Lagos [Porto Lagos]", "18470:02638", "Intra-block lower bound (02630..39): 02630=Kyoto < 02638 (5 empty blocks on p.026); corroborated by faint preceding 37435=Porto & idx_266 #69"),
    "15881": ("Drama", "18470:01161", "Intra-block upper bound (01160..69): 01161 < 01162=Drammen (3 empty blocks on p.011); corroborated by idx_267 #106 '40 U/20 Minen nach Drama'"),
    "29054": ("C", "18470:26584", "Intra-block upper bound (26580..89): 26584 < 26585=c, 26587=C (prev sorted block 26522=busy); 'Minen C/77'"),
}

# Empty-block codes identified directly via archival plaintext counterparts (no known entries in same 10-entry block)
PLAINTEXT_CORROBORATED = {
    "03433": ("parallel", "18470:23213", "Empty block 23210..19 (p.232 has 2 empty blocks: 10..19, 60..69, fitting between 23238=para & 23282=park); directly identified via f362 'parallel der Küste'"),
    "16005": ("Cavalla", "18470:01235", "Empty block 01230..39 (2500 p.160 -> 18470 p.012 Ca-places; 3 empty blocks on p.012); directly identified via idx_266 #61 'Minenplan von Kavalla genehmigt'"),
}

# Original telegraph/scribal garbles whose intended plaintext is recovered via context / archival plaintext
CORRUPTION_NOTES = {
    "14178": ("seemeile en [orig. garble for 17178]", "18470:30658", "f384 HD clearly writes 14178 (collides w/ sister 89734 'dja'); f362 plaintext 'sm' proves 1-digit original garble for 17178=seemeile en (18470:22958)"),
    "41919": ("cirka [orig. garble; dict collision 'krin']", "18470:14149", "f384 HD clearly writes 41919 (collides w/ 2500 'krin'); f362 plaintext proves telegraph garble for 'cirka'"),
    "37292": ("mine -n [prob. scribal/garbled 37273]", "18470:08872", "f399 HD clearly reads '37292'; context 'Wann sollen ... nach Badoma abgehen?' points to 37273=mine -n"),
    "38694": ("ost -en [orig. garble for 03869]", "18470:12674", "f384 HD reads '38694'; f362 plaintext '25.15 ost' proves 03869=ost -en with shifted/trailing '4'"),
}

# Unresolved codes: 4 unattested f377 codes + 1 unrecovered telegraph garble (09470)
UNRESOLVED_RANGES = {
    "09470": ("18470:14550", "GARBLE_UNRESOLVED: f399 HD clearly reads 9470 (collides w/ double-num 09570->14550 'wunderlich ::'); context requires U/20 mine count, original value unknown"),
    "04263": ("18470:07193", "Intra-block upper bound (07190..99): 07193 < 07194=abgesehen (prev sorted block 07168=abgeordnet -> abgeo..abges); f377 faded after 'Kap Fener', cf. f364 'angetrieben'"),
    "11453": ("18470:06783", "Intra-block (06780..89): 06782=. Alinea < 06783 < 06788=anständig; f377 after 04263?, cf. f364 'angetrieben'"),
    "03172": ("18470:23052", "Intra-block lower bound (23050..59): 23051=. < 23052 (p.230 gaps: re..rechtslage / reederei..referat / referent..reg / regimenter..); f377 before 'legen'"),
    "39296": ("18470:22376", "Intra-block (22370..79): 22374=ausgezeichnet < 22376 < 22377=auszug; f377 modifier before 'legen'"),
}


def shift_25_to_18(item25: str) -> str:
    """Deterministic Code 2500 -> Code 18470 block-shift-2 inverse within 0..4 and 5..9."""
    t = int(item25[0])
    u = item25[1]
    t18 = (t - 2) % 5 if t < 5 else 5 + ((t - 7) % 5)
    return f"{t18}{u}"


def main():
    msgs = json.load(open(os.path.join(BASE, "msgs_12025.json")))
    vocab = json.load(open(os.path.join(BASE, "confirmed_vocab_12025.json")))

    # 1. Verify deterministic block-shift-2 across ALL mapped entries in vocab and local tables
    shift_checked = 0
    for code, v in vocab.items():
        c18 = v.get("code_18470") or ""
        if len(c18) == 5:
            expected_item = shift_25_to_18(code[3:])
            assert c18[3:] == expected_item, f"Vocab shift mismatch: 2500:{code} -> 18470:{c18} (expected item {expected_item})"
            shift_checked += 1
    for tbl_name, tbl in [
        ("BRACKETED", BRACKETED_RECONSTRUCTIONS),
        ("PLAINTEXT_CORR", PLAINTEXT_CORROBORATED),
        ("GARBLE_CORR", CORRUPTION_NOTES),
    ]:
        for code, (_, c18_tag, _) in tbl.items():
            c18 = c18_tag.replace("18470:", "")
            assert c18[3:] == shift_25_to_18(code[3:]), f"{tbl_name} shift mismatch: {code} -> {c18}"
    for code, (c18_tag, _) in UNRESOLVED_RANGES.items():
        c18 = c18_tag.replace("18470:", "")
        assert c18[3:] == shift_25_to_18(code[3:]), f"UNRESOLVED shift mismatch: {code} -> {c18}"

    tier_tok_counts = Counter()
    tier_uniq = {}

    for m in msgs:
        mid = m["id"]
        dt = DATE_CORRECTIONS.get(mid, m["date"])
        print(f"\n=== {mid} | {m['number']} | {dt} (frame {m['frames']}) ===")
        for raw in m["text"].split():
            corr_note = ""
            if (mid, raw) in MANUSCRIPT_CORRECTIONS:
                code, corr_note = MANUSCRIPT_CORRECTIONS[(mid, raw)]
            else:
                code = raw.replace("?", "").zfill(5)

            v = vocab.get(code, {})
            if v.get("tier", "").startswith("CONFIRMED"):
                tier = "CONFIRMED"
                word = v["word"]
                extra = f"18470:{v.get('code_18470') or '-'}"
            elif code in BRACKETED_RECONSTRUCTIONS:
                tier = "BRACKETED"
                word, c18, _ = BRACKETED_RECONSTRUCTIONS[code]
                extra = c18
            elif code in PLAINTEXT_CORROBORATED:
                tier = "PT_CORROB"
                word, c18, _ = PLAINTEXT_CORROBORATED[code]
                extra = c18
            elif code in CORRUPTION_NOTES:
                tier = "GARBLE_CORR"
                word, c18, _ = CORRUPTION_NOTES[code]
                extra = c18
            else:
                tier = "UNRESOLVED"
                c18, rng = UNRESOLVED_RANGES.get(code, ("?", "?"))
                word = "[GARBLE: orig. count unknown]" if code == "09470" else f"[? {rng.split(')')[0]})]"
                extra = c18

            tier_tok_counts[tier] += 1
            tier_uniq[code] = tier
            mark = f"  *CORR: {corr_note}" if corr_note else ""
            print(f"  {raw:>7} -> {code} [{tier:<11}] {word:<42} ({extra}){mark}")

    # 2. Compute strict standard coverage
    uniq_counts = Counter(tier_uniq.values())
    total_tok = sum(tier_tok_counts.values())
    total_uniq = len(tier_uniq)
    solved_u = total_uniq - uniq_counts["UNRESOLVED"]
    solved_t = total_tok - tier_tok_counts["UNRESOLVED"]

    # 3. Compute conservative raw-transcript floor (0 manuscript corrections, excluding 09470 & 41919)
    raw_uniq = {}
    raw_tok_counts = Counter()
    for m in msgs:
        for raw in m["text"].split():
            rc = raw.replace("?", "").zfill(5)
            rv = vocab.get(rc, {})
            if rv.get("tier", "").startswith("CONFIRMED"):
                rt = "CONFIRMED"
            elif rc in BRACKETED_RECONSTRUCTIONS:
                rt = "BRACKETED"
            elif rc in PLAINTEXT_CORROBORATED:
                rt = "PT_CORROB"
            elif rc in CORRUPTION_NOTES:
                rt = "GARBLE_CORR"
            else:
                rt = "UNRESOLVED"
            raw_tok_counts[rt] += 1
            raw_uniq[rc] = rt
    raw_u_cnt = Counter(raw_uniq.values())
    raw_tot_u = len(raw_uniq)
    raw_solved_u = raw_tot_u - raw_u_cnt["UNRESOLVED"]
    raw_solved_t = total_tok - raw_tok_counts["UNRESOLVED"]

    print("\n" + "=" * 78)
    print("STRICT STANDARD COVERAGE (Post-audit, 7 verified manuscript restorations)")
    print("=" * 78)
    for k in ("CONFIRMED", "BRACKETED", "PT_CORROB", "GARBLE_CORR", "UNRESOLVED"):
        print(f"  {k:<12}: {uniq_counts[k]:>2}/{total_uniq} unique ({uniq_counts[k]/total_uniq*100:5.1f}%) | "
              f"{tier_tok_counts[k]:>3}/{total_tok} tokens ({tier_tok_counts[k]/total_tok*100:5.1f}%)")
    print("-" * 78)
    print(f"  CONFIRMED   : {uniq_counts['CONFIRMED']:>2}/{total_uniq} unique ({uniq_counts['CONFIRMED']/total_uniq*100:5.1f}%) | "
          f"{tier_tok_counts['CONFIRMED']:>3}/{total_tok} tokens ({tier_tok_counts['CONFIRMED']/total_tok*100:5.1f}%)")
    print(f"  TOTAL SOLVED: {solved_u:>2}/{total_uniq} unique ({solved_u/total_uniq*100:5.1f}%) | "
          f"{solved_t:>3}/{total_tok} tokens ({solved_t/total_tok*100:5.1f}%)")
    print("-" * 78)
    print(f"  CONSERVATIVE RAW FLOOR (0 transcript corrections, excl. false collisions):")
    print(f"    CONFIRMED   : {raw_u_cnt['CONFIRMED']:>2}/{raw_tot_u} unique ({raw_u_cnt['CONFIRMED']/raw_tot_u*100:5.1f}%) | "
          f"{raw_tok_counts['CONFIRMED']:>3}/{total_tok} tokens ({raw_tok_counts['CONFIRMED']/total_tok*100:5.1f}%)")
    print(f"    TOTAL SOLVED: {raw_solved_u:>2}/{raw_tot_u} unique ({raw_solved_u/raw_tot_u*100:5.1f}%) | "
          f"{raw_solved_t:>3}/{total_tok} tokens ({raw_solved_t/total_tok*100:5.1f}%)")
    print("=" * 78)
    print(f"Block-shift-2 verified on {shift_checked}/{len(vocab)} vocabulary entries (1 tentative omitted).")

    assert shift_checked == 85, f"Expected 85 shift-verified entries, got {shift_checked}"
    assert total_tok == 123
    assert total_uniq == 86
    assert uniq_counts["CONFIRMED"] == 64 and tier_tok_counts["CONFIRMED"] == 100
    assert uniq_counts["BRACKETED"] == 11 and tier_tok_counts["BRACKETED"] == 12
    assert uniq_counts["PT_CORROB"] == 2 and tier_tok_counts["PT_CORROB"] == 2
    assert uniq_counts["GARBLE_CORR"] == 4 and tier_tok_counts["GARBLE_CORR"] == 4
    assert uniq_counts["UNRESOLVED"] == 5 and tier_tok_counts["UNRESOLVED"] == 5
    assert solved_u == 81 and solved_t == 118
    assert raw_u_cnt["CONFIRMED"] == 58 and raw_tok_counts["CONFIRMED"] == 93
    print("ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
