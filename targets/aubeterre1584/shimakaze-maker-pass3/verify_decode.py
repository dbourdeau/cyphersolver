#!/usr/bin/env python3
"""
Phase 2 Deterministic Verification & Collation Script — Cyphersolver Catalogue #11373 (targets/aubeterre1584).

Reads:
  - work/transcription_pass3.tsv
  - work/key_reconciled.tsv
  - targets/aubeterre1584/texts/transcription.txt (baseline comparison)
  - targets/aubeterre1584/key.tsv (baseline comparison)

Deterministically produces:
  - work/decode_pass3.txt   : 100% unedited mechanical output of key_reconciled.tsv applied to transcription_pass3.tsv
  - work/reading_pass3.md   : line-by-line collation (ciphertext, unedited decode, strict cross-letter decode, verified f. 69r,
                              bracketed French reading, and English translation) + automated zero-unmarked-edit assertion
  - work/verify_metrics.json: exact quantitative metrics across Tier 1 (strict cross-letter only),
                              Tier 2 (cross-letter + 2x intra-doc, 0 singletons), and Tier 3 (full reconciled key)
"""

from __future__ import annotations

import collections
import json
import re
from pathlib import Path

WORK = Path(__file__).resolve().parent
TARGET = WORK.parent
ROOT = TARGET.parent.parent


def load_pass3(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    header = None
    with path.open("r", encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if header is None:
                header = parts
                continue
            rows.append(dict(zip(header, parts)))
    return rows


def load_reconciled_key(path: Path) -> dict[str, dict[str, str]]:
    key: dict[str, dict[str, str]] = {}
    header = None
    with path.open("r", encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if header is None:
                header = parts
                continue
            row = dict(zip(header, parts))
            lbl = row["label"]
            assert lbl not in key, f"Duplicate label in key_reconciled.tsv: {lbl}"
            key[lbl] = row
    return key


def decode_line(tokens: list[str], key: dict[str, dict[str, str]], allowed_tiers: set[str]) -> str:
    """100% unedited mechanical decode using only key entries whose evidence_tier is in allowed_tiers."""
    out: list[str] = []
    for tok in tokens:
        entry = key.get(tok)
        if entry is None or entry["evidence_tier"] not in allowed_tiers or entry["value"] == "<UNMAPPED>":
            out.append(f"<{tok}>")
        elif entry["value"] == "":
            out.append("·")
        else:
            out.append(entry["value"])
    return "".join(out)


def verify_and_generate() -> dict:
    p3_rows = load_pass3(WORK / "transcription_pass3.tsv")
    key = load_reconciled_key(WORK / "key_reconciled.tsv")

    # Group Pass-3 tokens by line preserving order
    line_order: list[str] = []
    by_line: dict[str, list[str]] = collections.defaultdict(list)
    for r in p3_rows:
        lid = r["line"]
        if lid not in by_line:
            line_order.append(lid)
        by_line[lid].append(r["label"])

    all_tokens = [r["label"] for r in p3_rows]
    tok_counts = collections.Counter(all_tokens)

    # Integrity assertions: every Pass-3 label must exist in key_reconciled.tsv and counts must match
    missing_in_key = sorted(set(tok_counts) - set(key))
    assert not missing_in_key, f"Labels in Pass 3 missing from key_reconciled.tsv: {missing_in_key}"
    for lbl, entry in key.items():
        expected = int(entry["fr15568_count"])
        actual = tok_counts.get(lbl, 0)
        assert expected == actual, f"Count mismatch for {lbl}: key_reconciled says {expected}, Pass 3 has {actual}"

    # Define 3 evidentiary tiers
    TIERS = {
        "tier1_strict_cross_letter": {"tier1_cross_letter"},
        "tier2_no_singletons": {"tier1_cross_letter", "tier2_intra_2x"},
        "tier3_full_reconciled": {"tier1_cross_letter", "tier2_intra_2x", "tier3_f69r_1x"},
    }

    # 1. Generate work/decode_pass3.txt (100% unedited mechanical output of Tier 3 full reconciled key)
    decode_lines_t3: list[tuple[str, str]] = []
    decode_lines_t2: list[tuple[str, str]] = []
    decode_lines_t1: list[tuple[str, str]] = []
    for lid in line_order:
        toks = by_line[lid]
        decode_lines_t3.append((lid, decode_line(toks, key, TIERS["tier3_full_reconciled"])))
        decode_lines_t2.append((lid, decode_line(toks, key, TIERS["tier2_no_singletons"])))
        decode_lines_t1.append((lid, decode_line(toks, key, TIERS["tier1_strict_cross_letter"])))

    decode_txt_out = [
        "# Unedited mechanical decode of work/transcription_pass3.tsv using work/key_reconciled.tsv (Full Reconciled Key: Grade C entries only; Grade M entries '?', '9Q', 'AL' strictly unmapped).",
        "# One value per active cipher token; verified nulls rendered '·'; unmapped tokens shown as <label>. Zero manual edits.",
    ]
    for lid, dstr in decode_lines_t3:
        decode_txt_out.append(f"{lid} {dstr}")
    (WORK / "decode_pass3.txt").write_text("\n".join(decode_txt_out) + "\n", encoding="utf-8")

    # 2. Exact token-level statistics per tier
    token_stats = {}
    for tname, allowed in TIERS.items():
        mapped_labels = [lbl for lbl in tok_counts if key[lbl]["evidence_tier"] in allowed and key[lbl]["value"] != "<UNMAPPED>"]
        unmapped_labels = [lbl for lbl in tok_counts if lbl not in mapped_labels]
        mapped_toks = sum(tok_counts[l] for l in mapped_labels)
        unmapped_toks = sum(tok_counts[l] for l in unmapped_labels)
        null_toks = sum(tok_counts[l] for l in mapped_labels if key[l]["value"] == "")
        letter_code_toks = mapped_toks - null_toks
        token_stats[tname] = {
            "total_active_tokens": len(all_tokens),
            "f68v_tokens": sum(len(by_line[l]) for l in line_order if l.startswith("f68v")),
            "f70r_tokens": sum(len(by_line[l]) for l in line_order if l.startswith("f70r")),
            "distinct_active_labels": len(tok_counts),
            "mapped_labels": len(mapped_labels),
            "unmapped_labels": len(unmapped_labels),
            "unmapped_label_counts": {l: tok_counts[l] for l in sorted(unmapped_labels)},
            "mapped_tokens": mapped_toks,
            "mapped_tokens_pct": round(100.0 * mapped_toks / len(all_tokens), 2),
            "letter_and_code_tokens": letter_code_toks,
            "null_tokens": null_toks,
            "unmapped_tokens": unmapped_toks,
        }

    # 3. Cipher-word-level accounting (strictly excluding clear-text spans per Cyphersolver 16 Nov 2026 rule!)
    # Each entry: (word_id, line_span, cipher_reading_t3, f69r_counterpart, word_count, labels_involved, notes)
    # Note: 'prince de Condé' is 3 words encoded by single code BB; apostrophe elisions d'aupres / l'atraper / n'i are 1 whitespace word each
    # (apostrophe-split count also computed separately for zero ambiguity).
    CIPHER_WORDS = [
        # f68v.l04-06
        ("f68v.l04", "de", "De", 1, ["TD", "PI"], ""),
        ("f68v.l04", "mon[?]sieur", "Monsieur", 1, ["8", "R", "o", "?", "S", "T", "D", "LZ", "m"], "scribal_blot_inside_intact_word"),
        ("f68v.l04", "le", "le", 1, ["k", "PI"], ""),
        ("f68v.l05", "prince de Condé", "prince de Condé", 3, ["BB"], "f69r_singleton_code_3words"),
        ("f68v.l05", "et", "et", 1, ["PI", "TZ"], ""),
        ("f68v.l05", "ne", "ne", 1, ["Z7", "x"], ""),
        ("f68v.l05", "part", "part", 1, ["Y4", "OS", "m", "4S"], ""),
        ("f68v.l05-06", "d'aupres", "d'auprès", 1, ["3", "CA", "OO", "PH", "1", "PI", "PW"], "elision"),
        ("f68v.l06", "de", "de", 1, ["TD", "D"], ""),
        ("f68v.l06", "luy", "luy", 1, ["DL", "H", "MU"], ""),
        ("f68v.l06", "ou", "Ou", 1, ["R", "OO"], ""),
        ("f68v.l06", "ie", "je", 1, ["w", "D"], ""),
        ("f68v.l06", "pourois", "pourrois", 1, ["UU", "m", "R", "E", "S"], "f69r_singleton_UU"),
        # clear: (a l'auanture) — EXCLUDED
        ("f68v.l07", "bien", "bien", 1, ["G9", "w", "PI", "c"], "f69r_singleton_c_allograph"),
        ("f68v.l07", "trouuer", "trouver", 1, ["4S", "m", "R", "H", "OO", "PI", "1"], ""),
        ("f68v.l07-08", "moyen", "moyen", 1, ["TO", "DO", "9", "PI", "Z7"], ""),
        ("f68v.l08", "de", "de", 1, ["TD", "D"], ""),
        ("f68v.l08", "l'atraper", "l'atraper", 1, ["k", "HS", "TZ", "m", "OS", "PH", "PI", "1"], "elision"),
        ("f68v.l08", "Mais", "Mais", 1, ["4"], ""),
        ("f68v.l09", "non", "non", 1, ["o", "R", "Z7"], ""),
        ("f68v.l09", "pas", "pas", 1, ["Y4", "CA", "S"], ""),
        ("f68v.l09", "sans", "sans", 1, ["PW", "HS", "Z7", "S"], ""),
        ("f68v.l09", "me", "me", 1, ["8", "D"], ""),
        ("f68v.l09-10", "randre", "randre", 1, ["m", "OS", "Z7", "TD", "m", "PI"], ""),
        ("f68v.l10", "le", "le", 1, ["M"], ""),
        ("f68v.l10", "plus", "plus", 1, ["PH", "DL", "LZ", "S"], ""),
        ("f68v.l10", "fort", "fort", 1, ["9S", "DO", "1", "4S"], ""),
        ("f68v.l10", "dans", "dans", 1, ["3", "CA", "o", "S"], ""),
        ("f68v.l10", "la", "la", 1, ["LA"], ""),
        ("f68v.l11", "ville", "ville", 1, ["X8"], "f69r_singleton_X8"),
        ("f68v.l11", "de", "de", 1, ["3", "PI"], ""),
        ("f68v.l11", "sainct", "St", 1, ["S", "OS", "E", "Z7", "7", "TZ"], ""),
        ("f68v.l11", "ian", "Jehan", 1, ["T", "CA", "o"], ""),
        # clear: (a quoy) — EXCLUDED
        ("f68v.l12", "ie", "je", 1, ["w", "D"], ""),
        ("f68v.l12", "me", "me", 1, ["8", "PI"], ""),
        ("f68v.l12", "metrois", "mectrois", 1, ["TO", "x", "4S", "m", "R", "E", "S"], ""),
        ("f68v.l13", "uoulontiers", "voluntiers", 1, ["LZ", "R", "OO", "XX", "DO", "Z7", "TZ", "E", "PI", "m", "S"], ""),
        ("f68v.l13", "an", "en", 1, ["HS", "o"], ""),
        ("f68v.l13-14", "deuoir", "debvoir", 1, ["3", "x", "H", "DM", "w", "1"], "intra_2x_DM"),
        ("f68v.l14", "de", "de", 1, ["TD", "PI"], ""),
        ("f68v.l14", "paruenir", "parvenir", 1, ["Y4", "CA", "m", "OO", "D", "Z7", "E", "m"], ""),
        # clear: (et) (m'an serois) — EXCLUDED
        ("f68v.l15", "presques", "presque", 1, ["Y4", "m", "D", "PW", "Q", "LZ", "PI", "S"], ""),
        ("f68v.l15-16", "aseu-urer", "asseure", 1, ["HS", "PW", "D", "H", "OO", "m", "PI", "1"], "scribal_linebreak_dittography_glossed"),
        ("f68v.l16", "de", "de", 1, ["3", "x"], ""),
        # cancelled spiral on l.16 tail — EXCLUDED (authorial deletion)
        ("f68v.l17", "n'i", "n'y", 1, ["Z7", "w"], "elision"),
        ("f68v.l17", "faillir", "faillir", 1, ["9S", "CA", "E", "DL", "k", "T", "m"], ""),
        ("f68v.l17", "Mais", "Mais", 1, ["4"], ""),
        ("f68v.l17", "ie", "Je", 1, ["w", "PI"], ""),
        ("f68v.l17", "doute", "doubte", 1, ["3", "R", "H", "4S", "D"], ""),
        ("f68v.l17", "[?9Q AL]", "(none)", 1, ["9Q", "AL"], "unresolved_margin_pair_extent_unknown"),
        ("f68v.l18", "que", "que", 1, ["AT"], ""),
        ("f68v.l18", "le", "le", 1, ["M"], ""),
        ("f68v.l18", "Roy", "Roy", 1, ["XB"], ""),
        ("f68v.l18", "le", "le", 1, ["M"], ""),
        ("f68v.l18", "trouuast", "trouvast", 1, ["4S", "m", "R", "LZ", "H", "HS", "S", "TZ"], ""),
        ("f68v.l18", "bon", "bon", 1, ["f", "DO", "Z7"], ""),
        # f70r: clear (honores moy tant mōsieur ∴) — EXCLUDED
        ("f70r.l01", "de", "de", 1, ["TD", "PI"], ""),
        ("f70r.l01", "me", "me", 1, ["8", "D"], ""),
        ("f70r.l02", "randre", "randre", 1, ["m", "HS", "Z7", "3", "1", "x"], ""),
        ("f70r.l02", "esclaircy", "esclarcy", 1, ["PI", "S", "CB", "DL", "CA", "T", "m", "7", "9"], ""),
        ("f70r.l02", "de", "de", 1, ["3", "PI"], ""),
        ("f70r.l02", "sa", "sa", 1, ["S", "CA"], ""),
        ("f70r.l03", "uoulonte", "volunté", 1, ["OO", "R", "LZ", "XX", "DO", "o", "4S", "PI"], ""),
        ("f70r.l03", "car", "Car", 1, ["4="], ""),
        ("f70r.l03", "pour", "po[u]r", 1, ["a"], ""),
        ("f70r.l03", "mourir", "mourir", 1, ["TO", "R", "OO", "m", "E", "1"], ""),
        ("f70r.l03", "ie", "je", 1, ["w", "PI"], ""),
        ("f70r.l04", "ne", "ne", 1, ["o", "D"], ""),
        ("f70r.l04", "uouldrois", "Voudrois", 1, ["LZ", "R", "OO", "DL", "TD", "m", "DO", "T", "S"], ""),
        ("f70r.l04", "faire", "f[air]e", 1, ["VE"], ""),
        ("f70r.l04", "chouse", "chose", 1, ["CB", "mh", "DM", "OO", "PW", "D"], "intra_2x_DM"),
        ("f70r.l05", "qui", "qui", 1, ["A"], ""),
        ("f70r.l05", "luy", "luy", 1, ["DL", "OO", "MU"], ""),
        ("f70r.l05", "despleut", "despleust", 1, ["3", "PI", "PW", "PH", "k", "D", "H", "4S"], ""),
    ]

    # Verify that the non-null tokens across CIPHER_WORDS match all non-null tokens in Pass 3!
    word_tokens_flat = [t for _, _, _, _, toks, _ in CIPHER_WORDS for t in toks]
    p3_nonnull_flat = [t for t in all_tokens if key[t]["value"] != ""]
    assert word_tokens_flat == p3_nonnull_flat, (
        f"CRITICAL: CIPHER_WORDS token stream ({len(word_tokens_flat)}) != Pass-3 non-null stream ({len(p3_nonnull_flat)})!"
    )

    total_cipher_words = sum(w[3] for w in CIPHER_WORDS)
    elision_count = sum(1 for w in CIPHER_WORDS if w[5] == "elision")

    word_stats = {}
    for tname, allowed in TIERS.items():
        # Strictest: ANY unmapped token inside a word (including '?' blot in mon<?>sieur) makes that word a hole
        holes_strict = 0
        hole_items_strict = []
        holes_excl_blot = 0
        hole_items_excl_blot = []

        for span, rd, f69, wc, toks, note in CIPHER_WORDS:
            unmapped_in_word = [t for t in toks if key[t]["evidence_tier"] not in allowed or key[t]["value"] == "<UNMAPPED>"]
            if unmapped_in_word:
                holes_strict += wc
                hole_items_strict.append(f"{span}:{rd}({wc}w; unmapped={unmapped_in_word})")
                if unmapped_in_word != ["?"]:
                    holes_excl_blot += wc
                    hole_items_excl_blot.append(f"{span}:{rd}({wc}w; unmapped={unmapped_in_word})")

        # In Tier 1, BT (2 occurrences) is also unmapped at clear-to-cipher boundaries
        bt_unmapped = 0 if "tier2_intra_2x" in allowed else tok_counts.get("BT", 0)

        sure_strict = total_cipher_words - holes_strict
        sure_excl_blot = total_cipher_words - holes_excl_blot
        word_stats[tname] = {
            "total_cipher_words": total_cipher_words,
            "total_cipher_words_if_elisions_split": total_cipher_words + elision_count,
            "sure_words_strict_incl_blot": sure_strict,
            "holes_strict_incl_blot": holes_strict,
            "read_share_strict_pct": round(100.0 * sure_strict / total_cipher_words, 2),
            "passes_95_bar_strict": (sure_strict / total_cipher_words) >= 0.95,
            "hole_items_strict": hole_items_strict,
            "sure_words_excl_scribal_blot": sure_excl_blot,
            "holes_excl_scribal_blot": holes_excl_blot,
            "read_share_excl_blot_pct": round(100.0 * sure_excl_blot / total_cipher_words, 2),
            "passes_95_bar_excl_blot": (sure_excl_blot / total_cipher_words) >= 0.95,
            "unmapped_boundary_BT_tokens": bt_unmapped,
            "read_share_if_BT_counted_as_holes_pct": round(
                100.0 * sure_strict / (total_cipher_words + bt_unmapped), 2
            ) if bt_unmapped else None,
        }

    # 4. Build work/reading_pass3.md (line-by-line collation + bracketed French reading + English translation)
    # Verified f. 69r counterparts per cipher line (from work/archivist_report.md)
    F69R_BY_LINE = {
        "f68v.l04": "De Monsieur le",
        "f68v.l05": "prince de Condé, et ne part d'aupr-",
        "f68v.l06": "-ès de luy, Ou je pourrois",
        "f68v.l07": "(a l'advanture) bien trouver m-",
        "f68v.l08": "-oyen de l'atraper, Mais",
        "f68v.l09": "non pas sans me rand-",
        "f68v.l10": "-re le plus fort dans la",
        "f68v.l11": "ville de St Jehan,",
        "f68v.l12": "(a quoy) je me mectrois",
        "f68v.l13": "voluntiers en de[b]-",
        "f68v.l14": "-voir de parvenir (Et)",
        "f68v.l15": "(m'an serois) presque asseu-",
        "f68v.l16": "-re de *(omits struck `auparauāt` & cancelled tail)*",
        "f68v.l17": "n'y faillir, Mais Je doubte *(nothing after doubte)*",
        "f68v.l18": "que le Roy le trouvast bon /",
        "f70r.l01": "(honnorez moy tant Monsieur) de me",
        "f70r.l02": "randre esclarcy de sa",
        "f70r.l03": "volunté, Car po[u]r mourir je",
        "f70r.l04": "ne Voudrois f[air]e chose",
        "f70r.l05": "qui luy despleust.",
    }

    CLEAR_PREFIX = {
        "f68v.l04": "(…il faict son bouclier) ",
        "f68v.l07": "(a lauanture) ",
        "f68v.l12": "(a quoy) ",
        "f68v.l15": "(m'an serois) ",
        "f68v.l16": "(~~auparauāt~~) ",
        "f70r.l01": "(honores moy tant mōsieur ∴) ",
    }
    CLEAR_SUFFIX = {
        "f68v.l14": " (et)",
        "f68v.l16": " *(~7 spiral-cancelled signs)*",
    }

    READING_LINES_T3 = {
        "f68v.l04": "(…il faict son bouclier) de mon[?]sieur le",
        "f68v.l05": "prince de Condé, et ne part d'aupr-",
        "f68v.l06": "-es de luy, ou je pourois",
        "f68v.l07": "(a l'auanture) bien trouuer m-",
        "f68v.l08": "-oyen de l'atraper. Mais",
        "f68v.l09": "non pas sans me rand-",
        "f68v.l10": "-re le plus fort dans la",
        "f68v.l11": "ville de sainct Jan,",
        "f68v.l12": "(a quoy) je me metrois",
        "f68v.l13": "voulontiers an de-",
        "f68v.l14": "-uoir de paruenir, (et)",
        "f68v.l15": "(m'an serois) presques aseu-",
        "f68v.l16": "(~~auparauāt~~) -urer de *(~7 spiral-cancelled signs)*",
        "f68v.l17": "n'i faillir. Mais je doute [?9Q AL]",
        "f68v.l18": "que le Roy le trouuast bon.",
        "f70r.l01": "(honores moy tant mōsieur ∴) de me",
        "f70r.l02": "randre esclaircy de sa",
        "f70r.l03": "voulonte, car pour mourir je",
        "f70r.l04": "ne vouldrois faire chouse",
        "f70r.l05": "qui luy despleut.",
    }

    # Automated check: verify READING_LINES_T3 matches decode_pass3.txt with ZERO unmarked letter edits!
    # Permitted editorial normalizations (stated in header): u/v, i/j, word spacing, hyphens, punctuation, apostrophes, clear-text (), italics *()*
    # Note: [?] in mon[?]sieur maps to <?> and [?9Q AL] maps to <9Q><AL>.
    t3_map = dict(decode_lines_t3)
    t1_map = dict(decode_lines_t1)
    norm_checks = []
    for lid in line_order:
        dec = t3_map[lid].replace("·", "").lower()
        dec_norm = dec.replace("j", "i").replace("v", "u").replace(" ", "").replace("é", "e")
        rd = READING_LINES_T3[lid]
        # Remove clear-text parentheticals and italic cancellation notes
        rd_cip = re.sub(r"\*\([^)]*\)\*", "", rd)
        rd_cip = re.sub(r"\([^)]*\)", "", rd_cip)
        rd_cip = rd_cip.replace("[?9Q AL]", "<9Q><AL>").replace("[?]", "<?>")
        rd_cip = re.sub(r"[\s.,;:'\-]", "", rd_cip).lower()
        rd_norm = rd_cip.replace("j", "i").replace("v", "u").replace("é", "e")
        assert rd_norm == dec_norm, f"UNMARKED EDIT DETECTED on {lid}: reading={rd_norm!r} vs decode={dec_norm!r}"
        norm_checks.append(lid)

    # Write work/reading_pass3.md
    md: list[str] = [
        "# Pass-3 Collation, Bracketed Reading & Translation — Cyphersolver Catalogue #11373 (`targets/aubeterre1584`)",
        "",
        "**Document:** David Bouchard, vicomte d'Aubeterre, to Nicolas de Neufville, seigneur de Villeroy, **5 May 1584** — BnF, Manuscrits, Français 15568, ff. 68v ll. 4–18 and 70r ll. 1–5 (`ark:/12148/btv1b9063927n`, views 76L & 77R), collated against the contemporary 1584 secretary decipherment on **f. 69r** (view 76R).",
        "",
        "**Conventions & Separation of Decryption from Reading (Cyphersolver Conventions, 16 Nov 2026):**",
        "- **Unedited mechanical decryption (`work/decode_pass3.txt`)** applies `work/key_reconciled.tsv` sign-by-sign to `work/transcription_pass3.tsv` with **zero edits** (`·` = verified null; `<label>` = unmapped Grade-M token).",
        "- **Reading normalizations applied (stated once here, not bracketed per word):** word division, line-wrap hyphens, modern punctuation/apostrophes (`d'aupres`, `l'atraper`, `n'i`), and `i`/`j` and `u`/`v` orthographic conventions (`ie` → `je`, `uoulontiers` → `voulontiers`, `uouldrois` → `vouldrois`, `ian` → `Jan`). All original 16th-century cipher spellings (`pourois`, `atraper`, `randre`, `sainct`, `metrois`, `an`, `presques`, `aseu-urer`, `doute`, `trouuast`, `esclaircy`, `chouse`, `despleut`) are preserved verbatim.",
        "- **Every unresolved or illegible element is explicitly bracketed and counted as a hole:** `[?]` (scribal ink blot inside `mon[?]sieur`, `f68v.l04#7`) and `[?9Q AL]` (unresolved 2-token margin pair after `doute`, `f68v.l17#18-19`, extent unknown → 1 hole). Automated check confirmed **0 unmarked letter departures** between `decode_pass3.txt` and the reading below across all 20 lines.",
        "- Clear-text spans in the manuscript appear in round brackets `(...)` and are **excluded** from cipher-word counts.",
        "- Note on **f. 69r-settled singletons (Tier 3 vs Tier 1):** Four signs (`BB` = `prince de Condé`, `X8` = `ville`, `UU` = `pou`, `c` = `n`) occur once each in fr. 15568 and are settled via f. 69r without cross-letter witnesses in fr. 15567/15566; two signs (`DM` = `o`, `BT` = entry null) occur twice inside fr. 15568. Both the **Full Reconciled** and **Strict Cross-Letter-Only** mechanical decodes are shown side-by-side below.",
        "",
        "## 1. Line-by-Line Collation (Ciphertext, Mechanical Decodes, and Verified f. 69r)",
        "",
        "| Line | Pass-3 Ciphertext (`transcription_pass3.tsv`) | Unedited Mechanical Decode — Full Reconciled (`decode_pass3.txt`) | Unedited Decode — Strict Cross-Letter Only (Tier 1) | Verified Contemporary 1584 Decipherment (`f. 69r`) |",
        "|---|---|---|---|---|",
    ]
    for lid in line_order:
        ct = " ".join(by_line[lid])
        d3 = CLEAR_PREFIX.get(lid, "") + f"`{t3_map[lid]}`" + CLEAR_SUFFIX.get(lid, "")
        d1 = CLEAR_PREFIX.get(lid, "") + f"`{t1_map[lid]}`" + CLEAR_SUFFIX.get(lid, "")
        f69 = F69R_BY_LINE[lid]
        md.append(f"| `{lid}` | `{ct}` | {d3} | {d1} | {f69} |")

    md.extend([
        "",
        "## 2. Continuous Reading of the Cipher Passages (Full Reconciled Key — Tier 3)",
        "",
        "*(Clear-text manuscript words in `(...)`, excluded from cipher-word counts; holes explicitly bracketed in `[...]`.)*",
        "",
        "> *(f. 68v, after clear « il faict son bouclier »)* de mon[?]sieur le prince de Condé, et ne part d'aupres de luy, ou je pourois *(a l'auanture)* bien trouuer moyen de l'atraper. Mais non pas sans me randre le plus fort dans la ville de sainct Jan, *(a quoy)* je me metrois voulontiers an deuoir de paruenir, *(et m'an serois)* presques aseu-urer¹ de *(~~auparauāt~~ / ~7 spiral-cancelled signs)* n'i faillir. Mais je doute [?9Q AL] que le Roy le trouuast bon.",
        ">",
        "> *(f. 70r, after clear « honores moy tant mōsieur ∴ »)* de me randre esclaircy de sa voulonte, car pour mourir je ne vouldrois faire chouse qui luy despleut.",
        "",
        "¹ *Note on `aseu-urer` (`f68v.l15#10–13` + `l.16#1–4`): every letter is decoded mechanically from Tomokiyo's cross-letter key and confirmed by the 1584 interlinear glosses (`a s e [u] / u r e r`). After writing `aseu` at the end of l. 15, d'Aubeterre began l. 16 with clear `auparauāt`, struck it through diagonally, and resumed from `u` (`urer` = 16th-c. `-er`/`-é` homophone for past participle *asseuré*, smoothed to `asseure` on f. 69r).*",
        "",
        "### Strict Cross-Letter-Only Reading (Tier 1 — Zero Reliance on f. 69r or fr. 15568-Only Signs)",
        "",
        "> `[?BT]` de mon[?]sieur le `[?BB]` et ne part d'aupres de luy, ou je `[?UU]`rois *(a l'auanture)* bie`[?c]` trouuer moyen de l'atraper. Mais non pas sans me randre le plus fort dans la `[?X8]` de sainct Jan, *(a quoy)* je me metrois voulontiers an deu`[?DM]`ir de paruenir, *(et m'an serois)* `[?BT]` presques aseu-urer de n'i faillir. Mais je doute `[?9Q AL]` que le Roy le trouuast bon. / *(honores moy tant mōsieur ∴)* de me randre esclaircy de sa voulonte, car pour mourir je ne vouldrois faire ch`[?DM]`use qui luy despleut.",
        "",
        "## 3. English Translation (Preserving Every Hole)",
        "",
        "> *[...He makes his shield]* of Mon[?]sieur the Prince of Condé, and never leaves his side, where I might *(by chance)* well find a way to catch him. But not without making myself the stronger in the town of Saint-Jean [-d'Angély], *(to which)* I would gladly set about achieving, *(and I would be)* almost sure¹ not to fail in it. But I doubt [?9Q AL] that the King would approve of it.",
        ">",
        "> *(Do me the honour, Monsieur,)* of letting me know clearly his will, for I would not, to die for it, do anything that displeased him.",
        "",
        "## 4. Verified Quantitative Summary (Cipher Words Only, Clear Text Excluded)",
        "",
        "| Evidentiary Tier | Active Mapped Tokens | Cipher Words (Sure / Total, Strict incl. Blot) | Read Share (Strict) | Sure / Total (Excl. Scribal Blot `?`) | Read Share (Excl. Blot) | Passes 95% Bar? |",
        "|---|---|---|---|---|---|---|",
    ])
    for label_nice, tkey in [
        ("Tier 1: Strict Cross-Letter Only (56 labels; 0 fr.15568-only)", "tier1_strict_cross_letter"),
        ("Tier 2: Cross-Letter + 2× Intra-Doc `DM`/`BT` (58 labels; 0 singletons)", "tier2_no_singletons"),
        ("Tier 3: Full Reconciled Key (62 labels: +4 f.69r singletons; `?`/`9Q`/`AL` unmapped)", "tier3_full_reconciled"),
    ]:
        ts = token_stats[tkey]
        ws = word_stats[tkey]
        h_str = "hole" if ws["holes_strict_incl_blot"] == 1 else "holes"
        hb_str = "hole" if ws["holes_excl_scribal_blot"] == 1 else "holes"
        md.append(
            f"| {label_nice} | **{ts['mapped_tokens']}/{ts['total_active_tokens']}** ({ts['mapped_tokens_pct']:.2f}%) "
            f"| **{ws['sure_words_strict_incl_blot']}/{ws['total_cipher_words']}** ({ws['holes_strict_incl_blot']} {h_str}) "
            f"| **{ws['read_share_strict_pct']:.2f}%** "
            f"| {ws['sure_words_excl_scribal_blot']}/{ws['total_cipher_words']} ({ws['holes_excl_scribal_blot']} {hb_str}) "
            f"| {ws['read_share_excl_blot_pct']:.2f}% "
            f"| **{'YES' if ws['passes_95_bar_strict'] else 'NO (read in part)'}** |"
        )
    md.append("")
    md.append("*(Note: In Tier 1, if the two unmapped clear-to-cipher boundary markers `BT` are additionally counted as 2 unknown-extent holes, strict read share is **66/78 = 84.62%**. If French apostrophe elisions `d'aupres`, `l'atraper`, `n'i` are split into 2 words each, total cipher words = 79 and Tier 3 strict read share is **77/79 = 97.47%**.)*")

    (WORK / "reading_pass3.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    metrics = {
        "pass3_verified_lines": len(line_order),
        "zero_unmarked_edits_verified_lines": len(norm_checks),
        "token_stats": token_stats,
        "word_stats": word_stats,
        "decode_pass3_lines": dict(decode_lines_t3),
        "decode_tier1_lines": dict(decode_lines_t1),
    }
    (WORK / "verify_metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return metrics


if __name__ == "__main__":
    m = verify_and_generate()
    print("VERIFICATION PASSED: 0 assertion failures, 0 unmarked edits across all 20 lines.")
    for k in ("tier1_strict_cross_letter", "tier2_no_singletons", "tier3_full_reconciled"):
        ts = m["token_stats"][k]
        ws = m["word_stats"][k]
        print(
            f"  {k}: tokens={ts['mapped_tokens']}/{ts['total_active_tokens']} ({ts['mapped_tokens_pct']}%), "
            f"words_strict={ws['sure_words_strict_incl_blot']}/{ws['total_cipher_words']} ({ws['read_share_strict_pct']}%), "
            f"words_excl_blot={ws['sure_words_excl_scribal_blot']}/{ws['total_cipher_words']} ({ws['read_share_excl_blot_pct']}%)"
        )
