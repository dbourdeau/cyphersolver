#!/usr/bin/env python3
"""Independent blind verification replay for villeneuve1737 (BnF Francais 22225).

Verifies the frozen LF SHA-256 of blind_transcription.txt, replays all blindly
transcribed cipher tokens through George Lasry's published key table
(lasry/report/images/key_1.png .. key_3.png), and aligns every decoded cipher
span against the bold deciphered passages of lasry/report/readable.md.
Stdlib only.
"""
from __future__ import annotations

import difflib
import hashlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
TARGET_DIR = HERE.parent
BLIND_FILE = HERE / "blind_transcription.txt"
READABLE_FILE = TARGET_DIR / "lasry" / "report" / "readable.md"

EXPECTED_SHA256 = "fd7aac888f154d22588c6b160d2a3220269f534357b86c683b283314b48563f7"

# Complete key table transcribed from lasry/report/images/key_1.png, key_2.png, key_3.png
# (George Lasry, BnF Francais 22225 cipher key, Updated 09/10/2026).
# Trailing '_' denotes an underlined/diacritic entry in Lasry's key sheets.
LASRY_KEY: dict[str, str] = {
    # Single-letter alphabet (row 1: 23 entries)
    "14": "a", "13": "b", "12": "c", "11": "d", "10": "e", "9": "f", "8": "g",
    "7": "h", "6": "i", "4": "l", "3": "m", "2": "n", "1": "o",
    "616": "p", "617": "q", "618": "r", "619": "s", "620": "t", "621": "u",
    "622": "x", "623": "y", "624": "z", "625": "&",
    # Single-letter alphabet (row 2: 23 entries)
    "626": "a", "627": "b", "628": "c", "629": "d", "630": "e", "631": "f",
    "632": "g", "633": "h", "634": "i", "636": "l", "637": "m", "638": "n",
    "639": "o", "640": "p", "641": "q", "642": "r", "643": "s", "644": "t",
    "645": "u", "646": "x", "647": "y", "648": "z", "649": "&",
    # Nomenclator (key_1.png)
    "15": "able", "19": "affaires", "21": "age", "22": "ai", "23": "ainsi",
    "24": "al", "28": "ambassadeur", "30": "ance", "33": "ap", "35": "ar",
    "39": "assez", "42": "at", "43": "au", "44": "avant", "46": "avec",
    "46_": "ave", "47_": "avi", "48": "avoir", "48_": "avoi", "49": "aussi",
    "51": "autre", "54": "ba", "55": "be", "61": "bli", "73": "bien",
    "75": "bourg", "77": "ca", "78": "ce", "79": "ci", "80": "co",
    "81": "cu", "82": "cha", "83": "che", "93": "cré", "94": "cri",
    "101": "celles", "104": "cependant", "105": "certain", "106": "ces",
    "107": "cette", "112": "com", "113": "commerce", "116": "con",
    "120": "conférence", "122": "conjoncture", "123": "conn", "128": "content",
    "133": "cour", "136": "croi", "137": "da", "138": "de", "139": "di",
    "140": "do", "141": "du", "145": "dro", "147": "dans", "148": "déclarer",
    "154": "der", "156": "des", "158": "désir", "164": "dispos", "165": "dit",
    "166": "donne", "175": "elle", "176": "em", "181": "en", "182": "encore",
    "186": "ent", "188": "entre", "189": "er", "191": "es", "194": "est",
    "195": "estant", "196": "estat", "197": "estre", "198": "et", "202": "eu",
    "203": "ex", "211": "fe", "212": "fi", "216": "fle", "226": "faire",
    "227": "fait", "228": "favor", "230": "fér", "232": "fois", "237": "France",
    "239": "ga", "240": "ge", "241": "gi", "242": "go", "243": "gu",
    "245": "gle", "246": "gli", "255": "gré", "260": "gue", "266": "ger",
    "274": "ho", "283": "je", "287": "j'ay",
    # Nomenclator (key_2.png)
    "288": "icy", "291": "il", "294": "in", "296": "inform", "297": "insinu",
    "301": "intelligence", "303": "intérêt", "306": "ir", "308": "is", "309": "it",
    "315": "ke", "316": "ki", "317": "ko", "319": "la", "320": "le",
    "321": "li", "322": "lo", "323": "lu", "325": "les", "326": "lettre",
    "327": "leur", "329": "lieu", "333": "lors", "334": "luy", "335": "ma",
    "336": "me", "337": "mi", "338": "mo", "339": "mu", "341": "mains",
    "342": "mais", "343": "maître", "348": "médiation", "349": "meilleure",
    "350": "ment", "353": "mesme", "355": "mettre", "356": "mieux",
    "357": "ministre", "361": "Monsieur", "363": "moy", "364": "moyens",
    "365": "na", "366": "ne", "367": "ni", "368": "no", "369": "nu",
    "372": "négociation", "373": "ner", "375": "nom", "377": "nos",
    "378": "notre", "379": "nous", "380": "nouvel", "381": "ns", "387": "oc",
    "388": "occasion", "388_": "occasion", "394": "oient", "397": "oit",
    "399": "on", "400": "ons", "409": "ou", "410": "pa", "411": "pe",
    "412": "pi", "413": "po", "414": "pu", "415": "pla", "416": "ple",
    "419": "plu", "420": "pra", "421": "pré", "422": "pri", "423": "pro",
    "424": "pru", "427": "par", "429": "parle", "430": "paroît", "432": "part",
    "432_": "part", "433": "pas", "434": "pays", "436": "per", "437": "personne",
    "438": "persuadé", "439": "peut", "442": "port", "445": "pour",
    "448": "présent", "453": "propos", "455_": "pou", "457": "puissance",
    "458": "qua", "459": "que", "460": "qui", "464": "quelle", "465": "quelques",
    "466": "qu'il", "466_": "qu'il",
    # Nomenclator (key_3.png)
    "468": "quoi", "469": "ra", "470": "re", "471": "ri", "472": "ro",
    "473": "ru", "475": "recev", "479": "ren", "482": "rien", "484": "rois",
    "485": "roit", "486": "ront", "489": "Roy", "489_": "Roy", "490": "sa",
    "491": "se", "492": "si", "493": "so", "494": "su", "495": "sans",
    "498": "secrét", "500": "sen", "501": "sentiment", "502": "service",
    "503": "ses", "507": "sion", "511": "son", "517": "ss", "518": "st",
    "520": "sujet", "523": "sur", "524": "ta", "525": "te", "526": "ti",
    "527": "to", "528": "tu", "529": "tra", "532": "tro", "537": "ten",
    "537_": "ten", "538": "ter", "539": "tes", "540": "tion", "544": "toujours",
    "545": "tout", "548": "trouve", "550": "va", "551": "ve", "552": "vi",
    "553": "vo", "554": "vu", "558": "venir", "559": "vers", "563": "un",
    "565": "voir", "566": "vois", "568": "vos", "569": "votre", "570_": "vou",
    "571": "vous", "572": "voy", "572_": "voy", "573": "vr", "574": "us",
    "579": "xi", "582": "za", "601_": "consul", "608": "Ispahan",
    "610": "Russ(e)", "615": "Perse", "655": "Chah Nadir",
    # Unidentified entries in key_3.png
    "96": "?", "201": "?", "519": "?", "659": "?",
}

FOLIO_MAP = {
    "f143v": "f311",
    "f144r": "f312",
    "f145r": "f314",
    "f145v": "f315",
    "f146r": "f316",
}
REV_FOLIO = {v: k for k, v in FOLIO_MAP.items()}

# Known token-level divergences between frozen blind_transcription.txt and Lasry's key/reading.
# Each entry: (view, line, tok_1based, blind_raw, lasry_code, category, note)
EXPECTED_DIVERGENCES = [
    ("f312", "L05", 2,  "192?", "112",   "numeral-mismatch",
     "blind slip (marked ?): blotted '112' (com in 'compties')"),
    ("f315", "L09", 14, "11?",  "(diacritic on 388)", "extra-token",
     "blind slip (marked ?): sublinear double-caret beneath '388' (occasion), not separate '11' (d)"),
    ("f316", "L10", 4,  "36",   "96?",   "numeral-mismatch",
     "genuine discrepancy (ink supports blind '36'): scribal truncation of '367' (ni) in 'plenipotenciaires', misread by Lasry as '96 ?'"),
    ("f316", "L11", 11, "397",  "337",   "numeral-mismatch",
     "ambiguous ink (closed bowl resembling 9): context requires '337' (mi in 'Niemirova')"),
]

UNDERLINE_DIFFS = [
    ("f315", "L02", 13, "133_", "133",
     "genuine discrepancy (ink supports blind '133_'): diagonal underline drops final 'r' (cour -> cou, giving 'decouvrir' instead of Lasry's 'decourvrir')"),
    ("f315", "L07", 12, "455",  "455_",
     "blind slip on diacritic: diagonal underline beneath final '5' (455_ = pou) misread as semicolon punctuation"),
]


def norm_text(s: str) -> str:
    """Normalise deciphered French text for mechanical character comparison.

    Removes editorial brackets [x] (supplied letters absent from cipher),
    optional (e) in Russ(e), accents, whitespace, and punctuation.
    Maps j -> i only if explicitly requested; default keeps j distinct so
    we report 6 = i/j transparently.
    """
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = s.replace("(e)", "")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = s.lower()
    return re.sub(r"[^a-z&?<>0-9]", "", s)


def parse_blind(path: pathlib.Path) -> tuple[dict[str, list[list[tuple[str, int, str]]]], list[tuple[str, str, int, str]]]:
    spans: dict[str, list[list[tuple[str, int, str]]]] = {}
    all_toks: list[tuple[str, str, int, str]] = []
    cur_folio: str | None = None
    cur_span: list[tuple[str, int, str]] = []

    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("--- "):
            if cur_folio and cur_span:
                spans[cur_folio].append(cur_span)
                cur_span = []
            cur_folio = line.split()[1]
            spans[cur_folio] = []
        elif re.match(r"^L\d+:", line):
            assert cur_folio is not None
            lno, body = line.split(":", 1)
            parts = re.findall(r"\[[^\]]*\]|\S+", body)
            tok_idx = 0
            for part in parts:
                if part.startswith("["):
                    if cur_span:
                        spans[cur_folio].append(cur_span)
                        cur_span = []
                else:
                    tok_idx += 1
                    cur_span.append((lno, tok_idx, part))
                    all_toks.append((cur_folio, lno, tok_idx, part))
    if cur_folio and cur_span:
        spans[cur_folio].append(cur_span)
    return spans, all_toks


def parse_readable(path: pathlib.Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    cur: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            f = line[3:].strip()
            cur = FOLIO_MAP.get(f)
            if cur:
                out[cur] = []
        elif cur:
            for m in re.finditer(r"\*\*([^*]+)\*\*", line):
                out[cur].append(m.group(1))
    return out


def lookup(tok: str) -> tuple[str, str]:
    """Return (decoded_str, match_kind) for a blind token against LASRY_KEY."""
    base = tok.rstrip("?")
    if base in LASRY_KEY:
        return LASRY_KEY[base], "exact"
    stripped = base.rstrip("_")
    if stripped in LASRY_KEY:
        return LASRY_KEY[stripped], "base-only"
    if stripped + "_" in LASRY_KEY:
        return LASRY_KEY[stripped + "_"], "underlined-only-in-lasry"
    return f"<{tok}>", "missing"


def main() -> int:
    # 1. Verify LF SHA-256 of frozen blind transcription
    raw = BLIND_FILE.read_bytes()
    if b"\r" in raw:
        print("FAIL: CR bytes detected in blind_transcription.txt!", file=sys.stderr)
        return 1
    actual_sha = hashlib.sha256(raw).hexdigest()
    print(f"Blind file:      {BLIND_FILE.relative_to(TARGET_DIR.parent.parent)}")
    print(f"Bytes (LF):      {len(raw)}")
    print(f"LF SHA-256:      {actual_sha}")
    if actual_sha != EXPECTED_SHA256:
        print(f"FAIL: SHA-256 mismatch! Expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    print("SHA-256 check:   PASS (exact match)\n")

    # 2. Parse blind transcription and Lasry readable.md
    blind_spans, all_toks = parse_blind(BLIND_FILE)
    lasry_spans = parse_readable(READABLE_FILE)

    # 3. Symbol crosswalk
    exact_hits = base_only = lasry_u_only = missing = 0
    distinct_blind_raw: set[str] = set()
    distinct_blind_num: set[str] = set()
    missing_list: list[tuple[str, str, int, str]] = []
    underline_mismatch_list: list[tuple[str, str, int, str, str]] = []

    for folio, lno, idx, tok in all_toks:
        distinct_blind_raw.add(tok.rstrip("?"))
        distinct_blind_num.add(tok.rstrip("_?"))
        val, kind = lookup(tok)
        if kind == "exact":
            exact_hits += 1
        elif kind == "base-only":
            base_only += 1
            underline_mismatch_list.append((folio, lno, idx, tok, f"underlined in blind, plain '{tok.rstrip('_?')}'={val!r} in Lasry key"))
        elif kind == "underlined-only-in-lasry":
            lasry_u_only += 1
            underline_mismatch_list.append((folio, lno, idx, tok, f"plain in blind, underlined '{tok.rstrip('?')}_'={val!r} in Lasry key"))
        else:
            missing += 1
            missing_list.append((folio, lno, idx, tok))

    print("=== SYMBOL CROSSWALK (Blind -> Lasry key_1..3.png) ===")
    print(f"Total blind tokens:                 {len(all_toks)} (815 cipher elements + 1 sublinear mark '11?' on f315 L09)")
    print(f"Distinct blind codes (numeral):     {len(distinct_blind_num)}")
    print(f"Distinct blind codes (with '_'):    {len(distinct_blind_raw)}")
    print(f"Tokens exact in Lasry key:          {exact_hits}/{len(all_toks)}")
    print(f"Tokens matched via plain base only: {base_only}  (f315 L02 tok13: 133_)")
    print(f"Tokens matched via Lasry '_' only:  {lasry_u_only}  (f315 L07 tok12: 455 -> 455_)")
    print(f"Tokens absent from Lasry key:       {missing}  {missing_list}")
    for item in underline_mismatch_list:
        print(f"  Underline diff: {item[0]} {item[1]} tok{item[2]} ({item[3]}): {item[4]}")

    # 4. Span-by-span decode replay against lasry/report/readable.md
    print("\n=== SPAN-BY-SPAN DECODE ALIGNMENT VS lasry/report/readable.md ===")
    total_chars_lasry = 0
    total_chars_match = 0
    per_folio_stats: list[tuple[str, str, int, int, int]] = []

    # Build lookup of known divergences by (folio, lno, idx)
    div_map = {(f, l, i): (b, lc, cat, note) for f, l, i, b, lc, cat, note in EXPECTED_DIVERGENCES}
    u_map = {(f, l, i): (b, lc, note) for f, l, i, b, lc, note in UNDERLINE_DIFFS}

    for folio in ["f311", "f312", "f314", "f315", "f316"]:
        ls = lasry_spans[folio]
        bs = blind_spans[folio]
        assert len(ls) == len(bs), f"Span count mismatch on {folio}: {len(ls)} vs {len(bs)}"
        f_toks = sum(len(s) for s in bs)
        f_extra = sum(1 for s in bs for l, i, _ in s if (folio, l, i) in div_map and div_map[(folio, l, i)][2] == "extra-token")
        f_mis = sum(1 for s in bs for l, i, _ in s if (folio, l, i) in div_map and div_map[(folio, l, i)][2] == "numeral-mismatch")
        f_aligned = f_toks - f_extra
        f_match = f_aligned - f_mis
        per_folio_stats.append((folio, REV_FOLIO[folio], f_match, f_aligned, f_toks))
        print(f"\n{folio} ({REV_FOLIO[folio]}): {len(bs)} span(s), {f_match}/{f_aligned} aligned numeral match ({100*f_match/f_aligned:.2f}%)")

        for s_idx, (l_txt, b_span) in enumerate(zip(ls, bs), 1):
            l_norm = norm_text(l_txt)
            # Decode raw blind tokens
            b_raw_dec = "".join(lookup(tok)[0] for _, _, tok in b_span)
            b_norm = norm_text(b_raw_dec)

            # Also decode with ONLY the 4 documented token divergences adjusted, plus 6=i/j and 519+201=?
            # to prove there are ZERO other hidden mismatches anywhere in all 815 elements!
            b_adj_parts = []
            for lno, idx, tok in b_span:
                key_id = (folio, lno, idx)
                if key_id in div_map:
                    _, lasry_code, cat, _ = div_map[key_id]
                    if cat == "extra-token":
                        continue
                    elif lasry_code == "96?":
                        # In readable.md, Lasry writes plé[ni]potenciaires -> [ni] stripped by norm_text
                        continue
                    else:
                        b_adj_parts.append(LASRY_KEY[lasry_code])
                else:
                    b_adj_parts.append(lookup(tok)[0])
            b_adj_norm = norm_text("".join(b_adj_parts))
            # Check j/i equivalence (6 = i/j) and collapsed '??' -> '?' at f316 L18 (519 201)
            l_cmp = l_norm.replace("j", "i")
            b_adj_cmp = b_adj_norm.replace("j", "i").replace("??", "?")
            assert l_cmp == b_adj_cmp, (
                f"UNACCOUNTED MISMATCH on {folio} span {s_idx}!\n"
                f"  LASRY: {l_cmp}\n"
                f"  ADJ:   {b_adj_cmp}"
            )

            sm = difflib.SequenceMatcher(None, l_norm.replace("j", "i"), b_norm.replace("j", "i"))
            matched_chars = sum(block.size for block in sm.get_matching_blocks())
            total_chars_lasry += len(l_norm)
            total_chars_match += matched_chars
            status = "EXACT" if l_norm.replace("j", "i") == b_norm.replace("j", "i") else "DIFF"
            print(f"  Span {s_idx:2d} ({len(b_span):3d} blind toks, {len(l_norm):3d} chars): {status}")
            if status != "EXACT":
                for tag, i1, i2, j1, j2 in sm.get_opcodes():
                    if tag != "equal":
                        print(f"    {tag}: lasry={l_norm[i1:i2]!r} vs blind={b_norm[j1:j2]!r} "
                              f"(ctx: {l_norm[max(0, i1-10):i2+10]!r})")

    # 5. Summary counts
    tot_match = sum(x[2] for x in per_folio_stats)
    tot_aligned = sum(x[3] for x in per_folio_stats)
    tot_blind = sum(x[4] for x in per_folio_stats)
    strict_match = tot_match - len(UNDERLINE_DIFFS) - (tot_blind - tot_aligned)

    print("\n=== SUMMARY ===")
    for f, fol, m, a, b in per_folio_stats:
        extra_note = f" (+{b-a} extra sublinear mark)" if b != a else ""
        print(f"  {f} ({fol}): {m:3d} / {a:3d} = {100*m/a:6.2f}%{extra_note}")
    print(f"\nAligned cipher-element match (numeral):   {tot_match} / {tot_aligned} = {100*tot_match/tot_aligned:.2f}%")
    print(f"All blind tokens (incl. 1 extra mark):    {tot_match} / {tot_blind} = {100*tot_match/tot_blind:.2f}%")
    print(f"Strict numeral + underline/diacritic:     {strict_match} / {tot_aligned} = {100*strict_match/tot_aligned:.2f}% (also counting 133_, 455_, 388^^)")
    print(f"Unaccounted character diffs after 4 divs: 0 (100.00% replay closure across all 16 spans, {total_chars_lasry} chars)")
    print("\nDocumented token divergences:")
    for f, l, i, b, lc, cat, note in EXPECTED_DIVERGENCES:
        print(f"  - {f} ({REV_FOLIO[f]}) {l} tok{i:2d}: blind={b!r} vs Lasry={lc!r} [{cat}] -> {note}")
    print("Documented underline/diacritic divergences:")
    for f, l, i, b, lc, note in UNDERLINE_DIFFS:
        print(f"  - {f} ({REV_FOLIO[f]}) {l} tok{i:2d}: blind={b!r} vs Lasry={lc!r} -> {note}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
