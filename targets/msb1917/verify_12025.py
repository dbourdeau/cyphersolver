#!/usr/bin/env python3
"""
Verification & reproducible decryption script for Cyphersolver #12025
(Minensonderkommando Bulgarien, Jan-Apr 1917, 6 messages, 123 tokens).

Cipher: Imperial German Diplomatic Code 2500 (no superencipherment),
a double-numbered, repaginated (scheme #3, block shift 2) variant of Code 18470.

Review-addressed edition:
  - Strictly separates raw-transcript CONFIRMED_RAW (58/87 unique, 93/123 tokens)
    from the 7 image-checked EMENDED groups (reaching 64/86 unique, 100/123 tokens).
  - Enforces deterministic shift_25_to_18() consistency across all 85 mapped entries.
  - Excludes false-friend telegraph garbles (09470, 41919) and original 1-digit garble
    (14178 -> 17178) from CONFIRMED_RAW and EMENDED.
  - Reports per-message clean rates both on raw transcription and after image check.

Transcription source: research/hunt_2026-12-22/nara_242/messages.json.
Code values: individual message citations from George Lasry, ww1ciphers.com.
No bulk codebook tables are redistributed.
"""
import json
import os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))

DATE_CORRECTIONS = {
    "nara242-107": "9 Januar 1917 (catalogue lists 31 January 1917)",
}

# 7 image-checked digit emendations/restorations, graded by palaeographic certainty on HD NARA TIFs
MANUSCRIPT_EMENDATIONS = {
    ("nara242-104", "1507?"): ("15075", "IMAGE-STRONG: f.377 l.7 crosses out '5075' and rewrites '15075' (keineswegs); matches f.364 'auf keinen Fall'"),
    ("nara242-105", "21842"): ("21892", "IMAGE-STRONG: f.384 l.5 pos 4 is a dark closed-loop '9' (halb ::), distinct from open-top '4' in 14178/30423"),
    ("nara242-105", "35423"): ("30423", "IMAGE-SUPPORTED: f.384 l.5 pos 2 is an oval '0' lacking the top-right flag of '5' in 35006/31530 -> 30423 (eine)"),
    ("nara242-105", "26721"): ("26729", "IMAGE-SUPPORTED: f.384 l.7 pos 5 descends below baseline like final '9' in 1259 (all '1's stop on baseline) -> 26729 (festgestellt ::)"),
    ("nara242-105", "36713?"): ("26713", "IMAGE-SUPPORTED: f.384 l.3 pos 1 retains the wavy base stroke unique to '2' -> 26713 (fen); matches f.362 'Kap Fener'"),
    ("nara242-104", "5805"): ("15805", "FADED/OMITTED-RESTORATION: f.377 l.4 left margin white-out band (or scribal omission of leading '1' as in l.7 '5075') -> [1]5805 (Dedeagatsch)"),
    ("nara242-105", "10436?"): ("10925", "PLAINTEXT-DEPENDENT: f.384 l.3 very faint (10..2. and faint '9' loop compatible, pos 5 too faint alone); restored via f.362 plaintext 'Kap Fener'"),
}

BRACKETED_RECONSTRUCTIONS = {
    "02776": ("Abgang", "18470:04456", "Intra-block unique slot (04450..59): 04455=abgabe -n < 04456 < 04457=abge"),
    "36202": ("U", "18470:09532", "Intra-block (09530..39): 09530=tzki < 09532 < 09533=u, 09535=U.; 'Minen U/20'"),
    "26696": ("E", "18470:30276", "Intra-block (30270..79): 30275=dz < 30276 < 30277=e; German naval E-Minen (EMA)"),
    "35006": ("Minute -n", "18470:09936", "Intra-block (09930..39): 09934=minus < 09936 < 09939=mir; corroborated by f.362 '40.55 / 25.15'"),
    "01351": ("roc / rock(s)", "18470:17781", "Intra-block (17780..89): 17780=röchel (ö=o) < 17781 < 17783=rod (nb: 17762='ro'); matches f.362 'Apostoli Rocks'"),
    "42025": ("lef", "18470:11005", "Intra-block lower bound (11000..09): 11003=leer < 11005 (next sorted block 11081=Legation); corroborated by f.267 index #109 'Lefteros Bucht'"),
    "31530": ("stol", "18470:21510", "Intra-block upper bound (21510..19): 21510 < 21511=stollen (prev sorted block 21536=stoffe); corroborated by f.362 '[Apo]-stol-i Rocks'"),
    "19451": ("Trümmer", "18470:19581", "Intra-block upper bound (19580..89): 19581 < 19583=trunk (prev sorted block 19566=trug; ü=u); corroborated verbatim by f.364/f.377"),
    "43608": ("Lagos [Porto Lagos]", "18470:02638", "Intra-block lower bound (02630..39): 02630=Kyoto < 02638 (5 empty blocks on p.026); corroborated by f.266 index #69 & faint unrecorded 37435=Porto on f.377"),
    "15881": ("Drama", "18470:01161", "Intra-block upper bound (01160..69): 01161 < 01162=Drammen (3 empty blocks on p.011); corroborated by f.267 index #106"),
    "29054": ("C", "18470:26584", "Intra-block upper bound (26580..89): 26584 < 26585=c, 26587=C (prev sorted block 26522=busy); 'Minen C/77'"),
}

PLAINTEXT_CORROBORATED = {
    "03433": ("parallel", "18470:23213", "Empty block 23210..19 (p.232 has 2 empty blocks: 10..19, 60..69); identified via f.362 'parallel der Küste'"),
    "16005": ("Cavalla", "18470:01235", "Empty block 01230..39 (2500 p.160 -> 18470 p.012 Ca-places; 3 empty blocks on p.012); identified via f.266 index #61"),
}

CORRUPTION_NOTES = {
    "14178": ("seemeile en [orig. garble for 17178]", "18470:30658", "f.384 HD clearly writes 14178 (collides w/ sister 89734 'dja'); f.362 plaintext 'sm' proves 1-digit original garble for 17178=seemeile en"),
    "41919": ("cirka [orig. garble; dict collision 'krin']", "18470:14149", "f.384 HD clearly writes 41919 (collides w/ 2500 'krin'); f.362 plaintext proves telegraph garble for 'cirka'"),
    "37292": ("mine -n [prob. scribal/garbled 37273]", "18470:08872", "f.399 HD clearly reads '37292'; context 'Wann sollen ... nach Badoma abgehen?' points to 37273=mine -n"),
    "38694": ("ost -en [orig. garble for 03869]", "18470:12674", "f.384 HD reads '38694'; f.362 plaintext '25.15 ost' proves 03869=ost -en with shifted/trailing '4'"),
}

UNRESOLVED_RANGES = {
    "09470": ("18470:14550", "GARBLE_UNRESOLVED: f.399 HD clearly reads 9470 (collides w/ double-num 09570->14550 'wunderlich ::'); U/20 mine count unknown"),
    "04263": ("18470:07193", "Intra-block upper bound (07190..99): 07193 < 07194=abgesehen (prev sorted block 07168=abgeordnet -> abgeo..abges); f.377 faded"),
    "11453": ("18470:06783", "Intra-block (06780..89): 06782=. Alinea < 06783 < 06788=anständig; f.377 after 04263?"),
    "03172": ("18470:23052", "Intra-block lower bound (23050..59): 23051=. < 23052 (p.230 gaps); f.377 before 'legen'"),
    "39296": ("18470:22376", "Intra-block (22370..79): 22374=ausgezeichnet < 22376 < 22377=auszug; f.377 modifier before 'legen'"),
}


def shift_25_to_18(item25: str) -> str:
    t = int(item25[0])
    u = item25[1]
    t18 = (t - 2) % 5 if t < 5 else 5 + ((t - 7) % 5)
    return f"{t18}{u}"


def main():
    msgs = json.load(open(os.path.join(BASE, "msgs_12025.json")))
    vocab = json.load(open(os.path.join(BASE, "confirmed_vocab_12025.json")))

    # Verify deterministic block-shift-2 on all 85 mapped entries
    shift_checked = 0
    for code, v in vocab.items():
        c18 = v.get("code_18470") or ""
        if len(c18) == 5:
            assert c18[3:] == shift_25_to_18(code[3:]), f"Shift mismatch: {code} -> {c18}"
            shift_checked += 1

    tok_counts = Counter()
    uniq_tier = {}
    per_msg = []

    for m in msgs:
        mid = m["id"]
        dt = DATE_CORRECTIONS.get(mid, m["date"])
        toks = m["text"].split()
        raw_clean = 0
        emended_clean = 0
        for raw in toks:
            is_emended = (mid, raw) in MANUSCRIPT_EMENDATIONS
            code = MANUSCRIPT_EMENDATIONS[(mid, raw)][0] if is_emended else raw.replace("?", "").zfill(5)
            v = vocab.get(code, {})
            if is_emended:
                tier = "EMENDED"
                emended_clean += 1
            elif v.get("tier", "").startswith("CONFIRMED"):
                tier = "CONFIRMED_RAW"
                raw_clean += 1
                emended_clean += 1
            elif code in BRACKETED_RECONSTRUCTIONS:
                tier = "BRACKETED"
            elif code in PLAINTEXT_CORROBORATED:
                tier = "PT_CORROB"
            elif code in CORRUPTION_NOTES:
                tier = "GARBLE_CORR"
            else:
                tier = "UNRESOLVED"
            tok_counts[tier] += 1
            # Track unique tier (if a code appears both raw and emended, e.g. 15805, keep CONFIRMED_RAW)
            if code not in uniq_tier or tier == "CONFIRMED_RAW":
                uniq_tier[code] = tier
        per_msg.append((mid, m["number"], len(toks), raw_clean, emended_clean))

    print("PER-MESSAGE CLEAN PUBLISHED-KEY RATES:")
    for mid, num, n, rc, ec in per_msg:
        print(f"  {mid} ({num:<7}): raw={rc:>2}/{n:<2} ({rc/n*100:5.1f}%) | incl. emended={ec:>2}/{n:<2} ({ec/n*100:5.1f}%)")

    total_tok = sum(tok_counts.values())
    print("\nOVERALL TOKEN BREAKDOWN (n=123):")
    for k in ("CONFIRMED_RAW", "EMENDED", "BRACKETED", "PT_CORROB", "GARBLE_CORR", "UNRESOLVED"):
        print(f"  {k:<14}: {tok_counts[k]:>3}/{total_tok} ({tok_counts[k]/total_tok*100:5.1f}%)")

    assert shift_checked == 85
    assert total_tok == 123
    assert tok_counts["CONFIRMED_RAW"] == 93
    assert tok_counts["EMENDED"] == 7
    assert tok_counts["BRACKETED"] == 12
    assert tok_counts["PT_CORROB"] == 2
    assert tok_counts["GARBLE_CORR"] == 4
    assert tok_counts["UNRESOLVED"] == 5
    print(f"Block-shift-2 verified on {shift_checked}/86 vocabulary entries.")
    print("ALL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
