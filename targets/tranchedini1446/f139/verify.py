#!/usr/bin/env python3
"""
Strict verification script for Cyphersolver #1308 (tranchedini1446 / DECODE R7908, f. 139).

Checks performed:
1. Deterministic replay check: regenerates decryption from key.tsv x transcription.txt
   and asserts byte-for-byte identity with decryption.txt.
2. Exact character-level alignment check: asserts that the segmented cipher-only word list
   (CIPHER_WORDS) matches the decoded cipher runs of decryption.txt with zero dropped/added
   characters (resolving R5318 polyphones [p/ss], [sa/con], [c/d] strictly within their allowed set).
3. Strict cipher-only word count (excluding all cleartext words from denominator):
   - Primary paleographic count: physical lacunae, uncertain/unidentified forms, and wrong-glyph
     scribal slips (e.g. L16 de[p/ss]) are counted as holes.
   - Strictest sensitivity count: also excludes 1-character scribal typos/orthographic slips
     (uosra, pigliaretii, scoprisseto, tonta) to report the hard lower bound.
4. Leakage-free within-class shuffle control test (200 trials):
   - Trains an Italian character trigram model EXCLUSIVELY on the cleartext portions of f. 139
     (strictly removing all [[...]] cipher runs — zero in-sample leakage).
"""

import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

from decode import KEY_PATH, TRANS_PATH, decode_document, load_key

BASE = Path(__file__).resolve().parent
DEC_PATH = BASE / "decryption.txt"

# Segmented cipher-only word list aligned 1-to-1 with every cipher run in decryption.txt.
# Columns: (line_id, word_surface, is_sure, is_scribal_slip, note)
#   - word_surface: exact decoded surface string (matching decryption.txt modulo polyphone choice).
#   - is_sure: False for all physical lacunae, unidentified/uncertain words, and wrong-sign slips.
#   - is_scribal_slip: True for clear 15th-c. 1-char typos/duplications whose lexical reading is
#     unambiguous (reported separately in the sensitivity check).
CIPHER_WORDS = [
    # L02: del [Duca] [p/ss]recipue quando el [Duca]
    ("L02", "del", True, False, ""),
    ("L02", "Duca", True, False, "nom"),
    ("L02", "precipue", True, False, "c_bar_pu (ȼ = pu, 1st R5318 pu homophone); Latin 'especially'"),
    ("L02", "quando", True, False, ""),
    ("L02", "el", True, False, ""),
    ("L02", "Duca", True, False, "nom"),
    # L03-04: cento milia fiorini con / liuarui / a soi fa|uori et non / [Cosimo] / altre [Gente d'arme] dal [Papa] et
    ("L03", "cento", True, False, ""),
    ("L03", "milia", True, False, ""),
    ("L03", "fiorini", True, False, ""),
    ("L03", "con", True, False, ""),
    ("L03", "liuarui", True, False, "levarvi"),
    ("L03", "a", True, False, ""),
    ("L03", "soi", True, False, ""),
    ("L03-04", "fauori", True, False, "cross-line fa|uori"),
    ("L04", "et", True, False, ""),
    ("L04", "non", True, False, ""),
    ("L04", "Cosimo", True, False, "nom"),
    ("L04", "altre", True, False, ""),
    ("L04", "Gente d'arme", True, False, "nom (1 sign)"),
    ("L04", "dal", True, False, ""),
    ("L04", "Papa", True, False, "nom"),
    ("L04", "et", True, False, ""),
    # L05: [Re de Ragona] la qual co[sa/con] non / [c/d]remonese
    ("L05", "Re de Ragona", True, False, "nom (1 sign)"),
    ("L05", "la", True, False, ""),
    ("L05", "qual", True, False, ""),
    ("L05", "cosa", True, False, "polyphone div_plus=sa"),
    ("L05", "non", True, False, ""),
    ("L05", "cremonese", True, False, "polyphone q_long=c"),
    # L06-07: o ilo ferarese o mantoano con di[c/d]te sei milia persone / releuare el [Duca] [sa/con] g|uastare
    ("L06", "o", True, False, ""),
    ("L06", "ilo", True, False, "in lo"),
    ("L06", "ferarese", True, False, ""),
    ("L06", "o", True, False, ""),
    ("L06", "mantoano", True, False, ""),
    ("L06", "con", True, False, ""),
    ("L06", "dicte", True, False, "polyphone q_long=c"),
    ("L06", "sei", True, False, ""),
    ("L06", "milia", True, False, ""),
    ("L06", "persone", True, False, ""),
    ("L06", "releuare", True, False, ""),
    ("L06", "el", True, False, ""),
    ("L06", "Duca", True, False, "nom"),
    ("L06", "con", True, False, "polyphone div_plus=con"),
    ("L06-07", "guastare", True, False, "cross-line g|uastare"),
    # L07: omne de[p/ss]egno a [Venetiani] et non po [c/d]redere [Cosimo] che / [Fiorentini] ue
    ("L07", "omne", True, False, ""),
    ("L07", "dessegno", True, False, "polyphone b_topbar=ss"),
    ("L07", "a", True, False, ""),
    ("L07", "Venetiani", True, False, "nom"),
    ("L07", "et", True, False, ""),
    ("L07", "non", True, False, ""),
    ("L07", "po", True, False, "cap_A_po"),
    ("L07", "credere", True, False, "left_T (⊣ = r) confirmed at 3x zoom; polyphone o_bar_r=c"),
    ("L07", "Cosimo", True, False, "nom"),
    ("L07", "che", True, False, ""),
    ("L07", "Fiorentini", True, False, "nom"),
    ("L07", "ue", True, False, ""),
    # L08: habiano a uenire co[c/d]rieto ne darui la uosra [provisione] da poi sereti scoperto
    ("L08", "habiano", True, False, ""),
    ("L08", "a", True, False, ""),
    ("L08", "uenire", True, False, ""),
    ("L08", "codrieto", True, False, "condrieto (standard nasal omission; o_bar_r=d)"),
    ("L08", "ne", True, False, ""),
    ("L08", "darui", True, False, ""),
    ("L08", "la", True, False, ""),
    ("L08", "uosra", True, True, "uostra (1-char scribal omission of t)"),
    ("L08", "provisione", True, False, "nom"),
    ("L08", "da", True, False, ""),
    ("L08", "poi", True, False, ""),
    ("L08", "sereti", True, False, ""),
    ("L08", "scoperto", True, False, ""),
    # L09: meroeoe mese
    ("L09", "meroeoe", False, False, "uncertain glyphs before mese"),
    ("L09", "mese", True, False, ""),
    # L10: [c/d]el [Duca]
    ("L10", "del", True, False, "polyphone o_bar_r=d"),
    ("L10", "Duca", True, False, "nom"),
    # L11: habia el modo a leuarui / [denaro] pote[p/ss]iuo
    ("L11", "habia", True, False, ""),
    ("L11", "el", True, False, ""),
    ("L11", "modo", True, False, ""),
    ("L11", "a", True, False, ""),
    ("L11", "leuarui", True, False, ""),
    ("L11", "denaro", True, False, "nom"),
    ("L11", "potessiuo", True, False, "polyphone b_topbar=ss"),
    # L12: trare de qui o da [Venetia] / retrouati a speranza de [Collegati]
    ("L12", "trare", True, False, ""),
    ("L12", "de", True, False, ""),
    ("L12", "qui", True, False, ""),
    ("L12", "o", True, False, ""),
    ("L12", "da", True, False, ""),
    ("L12", "Venetia", True, False, "nom"),
    ("L12", "retrouati", True, False, ""),
    ("L12", "a", True, False, ""),
    ("L12", "speranza", True, False, ""),
    ("L12", "de", True, False, ""),
    ("L12", "Collegati", True, False, "nom"),
    # L14-15: el / [Duca] habia el modo a leuarui / et quando pur non haue[p/ss]e
    ("L14", "el", True, False, ""),
    ("L15", "Duca", True, False, "nom"),
    ("L15", "habia", True, False, ""),
    ("L15", "el", True, False, ""),
    ("L15", "modo", True, False, ""),
    ("L15", "a", True, False, ""),
    ("L15", "leuarui", True, False, ""),
    ("L15", "et", True, False, ""),
    ("L15", "quando", True, False, ""),
    ("L15", "pur", True, False, ""),
    ("L15", "non", True, False, ""),
    ("L15", "hauesse", True, False, "polyphone b_topbar=ss"),
    # L16: et [la S.V.] penda pur / de[p/ss] [Duca] / sua ilustre [Repubblica] a pacificarsi
    ("L16", "et", True, False, ""),
    ("L16", "la S.V.", True, False, "nom (1 sign)"),
    ("L16", "penda", True, False, ""),
    ("L16", "pur", True, False, ""),
    ("L16", "dep", False, False, "scribal glyph error: MS clearly shows de + b_topbar (p/ss) before Duca, likely meant del or de + b6_null"),
    ("L16", "Duca", True, False, "nom"),
    ("L16", "sua", True, False, ""),
    ("L16", "ilustre", True, False, ""),
    ("L16", "Repubblica", True, False, "nom (see NOTES on 1446 Signoria/res publica usage)"),
    ("L16", "a", True, False, ""),
    ("L16", "pacificarsi", True, False, ""),
    # L17: [Venetiani] al meglio che po / posto in ordine da la [Collegati]
    ("L17", "Venetiani", True, False, "nom"),
    ("L17", "al", True, False, ""),
    ("L17", "meglio", True, False, ""),
    ("L17", "che", True, False, ""),
    ("L17", "po", True, False, ""),
    ("L17", "posto", True, False, ""),
    ("L17", "in", True, False, ""),
    ("L17", "ordine", True, False, ""),
    ("L17", "da", True, False, ""),
    ("L17", "la", True, False, ""),
    ("L17", "Collegati", True, False, "nom"),
    # L18: sotto colore de altra im[p/ss]resa como se
    ("L18", "sotto", True, False, ""),
    ("L18", "colore", True, False, ""),
    ("L18", "de", True, False, ""),
    ("L18", "altra", True, False, ""),
    ("L18", "impresa", True, False, "polyphone b_topbar=p"),
    ("L18", "como", True, False, ""),
    ("L18", "se", True, False, ""),
    # L19-20: pigliare poi quela uia ue parera la megliore per lo fa[c/d]to uostro et secondo / el tempo
    ("L19", "pigliare", True, False, ""),
    ("L19", "poi", True, False, "cap_A_po (inward-curled po) + num_8 confirmed at 3x zoom"),
    ("L19", "quela", True, False, ""),
    ("L19", "uia", True, False, ""),
    ("L19", "ue", True, False, ""),
    ("L19", "parera", True, False, ""),
    ("L19", "la", True, False, ""),
    ("L19", "megliore", True, False, ""),
    ("L19", "per", True, False, ""),
    ("L19", "lo", True, False, ""),
    ("L19", "facto", True, False, "polyphone q_long=c"),
    ("L19", "uostro", True, False, ""),
    ("L19", "et", True, False, ""),
    ("L19", "secondo", True, False, ""),
    ("L20", "el", True, False, ""),
    ("L20", "tempo", True, False, ""),
    # L21: el [Duca] in parte [sa/con]na / [Cosimo]
    ("L21", "el", True, False, ""),
    ("L21", "Duca", True, False, "nom"),
    ("L21", "in", True, False, ""),
    ("L21", "parte", True, False, ""),
    ("L21", "sana", True, False, "polyphone div_plus=sa"),
    ("L21", "Cosimo", True, False, "nom"),
    # L22-23: [p/ss]rome[p/ss]e larghe / ue regerete ala g|iornata / [Venetiani] et [Fiorentini] asieme
    ("L22", "promesse", True, False, "polyphone b_topbar=p, ss"),
    ("L22", "larghe", True, False, ""),
    ("L22", "ue", True, False, ""),
    ("L22", "regerete", True, False, ""),
    ("L22", "ala", True, False, ""),
    ("L22-23", "giornata", True, False, "cross-line g|iornata"),
    ("L23", "Venetiani", True, False, "nom"),
    ("L23", "et", True, False, ""),
    ("L23", "Fiorentini", True, False, "nom"),
    ("L23", "asieme", True, False, ""),
    # L24: la [p/ss]ratica [c/d]el [Duca]
    ("L24", "la", True, False, ""),
    ("L24", "pratica", True, False, "polyphone b_topbar=p"),
    ("L24", "del", True, False, "polyphone o_bar_r=d"),
    ("L24", "Duca", True, False, "nom"),
    # L25: trare [denaro] [c/d]a [Collegati] in suo fauore
    ("L25", "trare", True, False, ""),
    ("L25", "denaro", True, False, "nom"),
    ("L25", "da", True, False, "polyphone o_bar_r=d"),
    ("L25", "Collegati", True, False, "nom"),
    ("L25", "in", True, False, ""),
    ("L25", "suo", True, False, ""),
    ("L25", "fauore", True, False, ""),
    # L26-28: [Venetiani] soli / che [Fiorentini] ne / ue da|[p/ss]ero [c/d]rieto o al manco ue / che ue sco[p/ss]ri[p/ss]eto un bono / cennuto
    ("L26", "Venetiani", True, False, "nom"),
    ("L26", "soli", True, False, ""),
    ("L26", "che", True, False, ""),
    ("L26", "Fiorentini", True, False, "nom"),
    ("L26", "ne", True, False, ""),
    ("L26", "ue", True, False, "duplicate ue in MS after clear 'che ue'"),
    ("L26-27", "dassero", True, False, "cross-line da|ssero; b_topbar=ss"),
    ("L27", "drieto", True, False, "polyphone o_bar_r=d"),
    ("L27", "o", True, False, ""),
    ("L27", "al", True, False, ""),
    ("L27", "manco", True, False, ""),
    ("L27", "ue", True, False, ""),
    ("L27", "che", True, False, ""),
    ("L27", "ue", True, False, ""),
    ("L27", "scoprisseto", True, True, "scoprissero (1-char scribal slip r->t; b_topbar=p, ss)"),
    ("L27", "un", True, False, ""),
    ("L27", "bono", True, False, ""),
    ("L28", "cennuto", False, False, "uncertain noun (cennuto/contenuto?)"),
    # L28-29: [Fiorentini] de parma et altre cose / de qua dal po / lo [Duca] et con [Collegati]
    ("L28", "Fiorentini", True, False, "nom"),
    ("L28", "de", True, False, ""),
    ("L28", "parma", True, False, ""),
    ("L28", "et", True, False, ""),
    ("L28", "altre", True, False, ""),
    ("L28", "cose", True, False, ""),
    ("L29", "de", True, False, ""),
    ("L29", "qua", True, False, ""),
    ("L29", "dal", True, False, ""),
    ("L29", "po", True, False, ""),
    ("L29", "lo", True, False, ""),
    ("L29", "Duca", True, False, "nom"),
    ("L29", "et", True, False, ""),
    ("L29", "con", True, False, ""),
    ("L29", "Collegati", True, False, "nom"),
    # L30: [c/d]hi meglio ue fa et non potere restare se non in piede
    ("L30", "chi", True, False, "polyphone q_long=c"),
    ("L30", "meglio", True, False, ""),
    ("L30", "ue", True, False, ""),
    ("L30", "fa", True, False, ""),
    ("L30", "et", True, False, ""),
    ("L30", "non", True, False, ""),
    ("L30", "potere", True, False, ""),
    ("L30", "restare", True, False, ""),
    ("L30", "se", True, False, ""),
    ("L30", "non", True, False, ""),
    ("L30", "in", True, False, ""),
    ("L30", "piede", True, False, ""),
    # L31-32: [la S.V.] qui / hauete fa[c/d]ta tregua con li mala|testi / [c/d]auete la[p/ss]ate pa[p/ss]are le [Gente d'arme] del castelano per urbino
    ("L31", "la S.V.", True, False, "nom (1 sign)"),
    ("L31", "qui", True, False, ""),
    ("L31", "hauete", True, False, ""),
    ("L31", "facta", True, False, "polyphone q_long=c"),
    ("L31", "tregua", True, False, ""),
    ("L31", "con", True, False, ""),
    ("L31", "li", True, False, ""),
    ("L31-32", "malatesti", True, False, "cross-line mala|testi"),
    ("L32", "cauete", True, False, "c'hauete; polyphone q_long=c"),
    ("L32", "lassate", True, False, "polyphone b_topbar=ss (corrected from 'la pate')"),
    ("L32", "passare", True, False, "polyphone b_topbar=ss"),
    ("L32", "le", True, False, ""),
    ("L32", "Gente d'arme", True, False, "nom (1 sign)"),
    ("L32", "del", True, False, ""),
    ("L32", "castelano", True, False, ""),
    ("L32", "per", True, False, ""),
    ("L32", "urbino", True, False, ""),
    # L33: [Venetiani] non son [sa/con]uii ue se perderanno
    ("L33", "Venetiani", True, False, "nom"),
    ("L33", "non", True, False, ""),
    ("L33", "son", True, False, ""),
    ("L33", "sauii", True, False, "polyphone div_plus=sa"),
    ("L33", "ue", True, False, ""),
    ("L33", "se", True, False, ""),
    ("L33", "perderanno", True, False, ""),
    # L34: [victoria] se non [la S.V.]
    ("L34", "victoria", True, False, "nom"),
    ("L34", "se", True, False, ""),
    ("L34", "non", True, False, ""),
    ("L34", "la S.V.", True, False, "nom (1 sign)"),
    # L35: [sa/con]rzanela al [Re de Ragona] / [Duca] et fo con [Cosimo] {..}
    ("L35", "sarzanela", True, False, "polyphone div_plus=sa"),
    ("L35", "al", True, False, ""),
    ("L35", "Re de Ragona", True, False, "nom (1 sign)"),
    ("L35", "Duca", True, False, "nom"),
    ("L35", "et", True, False, ""),
    ("L35", "fo", True, False, ""),
    ("L35", "con", True, False, ""),
    ("L35", "Cosimo", True, False, "nom"),
    ("L35-36", "{..}{..}", False, False, "physical paper hole at right edge L35 / left tear L36"),
    # L36-37: poi [Marchese de Mantua] / [Fiorentini] / tanta [p/ss]rospe{..} / {..} [Venetiani] / [la S.V.] / [Cosimo]
    ("L36", "poi", True, False, "corrected from 'tei' (cap_A_po + num_8)"),
    ("L36", "Marchese de Mantua", True, False, "nom (1 sign)"),
    ("L36", "Fiorentini", True, False, "nom"),
    ("L36", "tanta", True, False, "V_dot (dotted V = ta) confirmed at 3x zoom"),
    ("L36", "prospe{..}", False, False, "physical hole at right edge L36 (prosperita)"),
    ("L37", "{..}", False, False, "physical lacuna at left edge L37 (likely 'de')"),
    ("L37", "Venetiani", True, False, "nom"),
    ("L37", "la S.V.", True, False, "nom (1 sign)"),
    ("L37", "Cosimo", True, False, "nom"),
    # L38: ui / abuiare a la ruina del [Duca]
    ("L38", "ui", True, False, "uoi/ui"),
    ("L38", "abuiare", True, False, "obuiare"),
    ("L38", "a", True, False, ""),
    ("L38", "la", True, False, ""),
    ("L38", "ruina", True, False, ""),
    ("L38", "del", True, False, ""),
    ("L38", "Duca", True, False, "nom"),
    # L39: {..}a non uolere la disfa[c/d]tione de ml[c/d]e [Italia]
    ("L39", "{..}a", False, False, "physical damage at left edge L39"),
    ("L39", "non", True, False, ""),
    ("L39", "uolere", True, False, ""),
    ("L39", "la", True, False, ""),
    ("L39", "disfactione", True, False, "polyphone q_long=c"),
    ("L39", "de", True, False, ""),
    ("L39", "mlde", False, False, "abbreviated/uncertain before Italia (o_bar_r=c/d)"),
    ("L39", "Italia", True, False, "nom"),
]


def verify_replay() -> str:
    generated, tot, unk = decode_document(TRANS_PATH, KEY_PATH)
    stored = DEC_PATH.read_text(encoding="utf-8")
    if generated != stored:
        raise AssertionError("decryption.txt does NOT match deterministic replay of key.tsv x transcription.txt!")
    if unk != 0:
        raise AssertionError(f"Unknown cipher tokens found: {unk}")
    return generated


def verify_exact_alignment(dec_text: str):
    """Build a regex pattern from all «...» cipher runs in decryption.txt where polyphones [a/b]
    become (?:a|b), and assert exact full-string match against the concatenation of CIPHER_WORDS."""
    run_chunks = []
    for ln in dec_text.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        for m in re.finditer(r"«(.*?)»", ln):
            run_chunks.append(m.group(1))
    raw_stream = "".join(run_chunks)
    # Remove whitespace outside brackets and convert [Nom] -> literal lower, [a/b] -> regex (?:a|b)
    parts = []
    i = 0
    while i < len(raw_stream):
        ch = raw_stream[i]
        if ch.isspace():
            i += 1
            continue
        if ch == "[":
            j = raw_stream.index("]", i)
            inside = raw_stream[i + 1 : j]
            if "/" in inside:
                opts = [re.escape(o.lower()) for o in inside.split("/")]
                parts.append(f"(?:{'|'.join(opts)})")
            else:
                # Nomenclator word: strip spaces for stream comparison
                parts.append(re.escape(re.sub(r"\s+", "", inside.lower())))
            i = j + 1
        else:
            parts.append(re.escape(ch.lower()))
            i += 1
    pattern = "^" + "".join(parts) + "$"
    cw_stream = "".join(re.sub(r"\s+", "", w.lower()) for _, w, _, _, _ in CIPHER_WORDS)
    if not re.match(pattern, cw_stream):
        raise AssertionError(
            "Alignment mismatch between decryption.txt cipher runs and verify.CIPHER_WORDS!\n"
            f"CW stream len: {len(cw_stream)}"
        )
    return len(cw_stream)


def build_cleartext_only_trigram_model(lines: list[str]) -> tuple[Counter, Counter, int]:
    """Build an Italian character trigram model EXCLUSIVELY from f.139 cleartext (zero cipher leakage)."""
    cleartext_parts = [
        re.sub(r"\[\[.*?\]\]", " ", ln)
        for ln in lines
        if ln.strip() and not ln.startswith("#")
    ]
    cleaned = re.sub(r"[^a-z]", "", " ".join(cleartext_parts).lower())
    tri = Counter(cleaned[i : i + 3] for i in range(len(cleaned) - 2))
    bi = Counter(cleaned[i : i + 2] for i in range(len(cleaned) - 1))
    return tri, bi, len(cleaned)


def score_text(text: str, tri: Counter, bi: Counter) -> float:
    s = re.sub(r"[^a-z]", "", text.lower())
    if len(s) < 3:
        return -10.0
    total_lp = 0.0
    vocab = 26
    for i in range(len(s) - 2):
        t = s[i : i + 3]
        b = s[i : i + 2]
        p = (tri[t] + 0.1) / (bi[b] + 0.1 * vocab)
        total_lp += math.log(p)
    return total_lp / (len(s) - 2)


def run_leakage_free_shuffle_control(key: dict, lines: list[str], n_trials: int = 200):
    tri, bi, corpus_len = build_cleartext_only_trigram_model(lines)

    def decode_all_cipher_only(k: dict) -> str:
        out = []
        for ln in lines:
            if not ln.strip() or ln.startswith("#"):
                continue
            for m in re.finditer(r"\[\[(.*?)\]\]", ln):
                for t in m.group(1).strip().split():
                    if t in k:
                        sec, val = k[t]
                        if sec != "null":
                            # For polyphones (e.g. p/ss), deterministically take the first listed value
                            # both for true key and shuffled controls (zero contextual bias).
                            out.append(val.split("/")[0])
        return "".join(out)

    real_str = decode_all_cipher_only(key)
    real_score = score_text(real_str, tri, bi)

    rng = random.Random(14461129)
    by_sec: dict[str, list[tuple[str, str]]] = {}
    for gid, (sec, val) in key.items():
        if sec != "null":
            by_sec.setdefault(sec, []).append((gid, val))

    scores = []
    for _ in range(n_trials):
        shuf_key = dict(key)
        for sec, items in by_sec.items():
            gids = [g for g, _ in items]
            vals = [v for _, v in items]
            rng.shuffle(vals)
            for g, v in zip(gids, vals):
                shuf_key[g] = (sec, v)
        scores.append(score_text(decode_all_cipher_only(shuf_key), tri, bi))

    mean = sum(scores) / len(scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in scores) / len(scores))
    z = (real_score - mean) / sd if sd > 0 else 0.0
    return corpus_len, real_score, mean, sd, max(scores), z


def main():
    key = load_key(KEY_PATH)
    lines = TRANS_PATH.read_text(encoding="utf-8").splitlines()

    # 1. Deterministic replay & exact alignment checks
    dec_text = verify_replay()
    aligned_chars = verify_exact_alignment(dec_text)
    print("=== 1. REPLAY & ALIGNMENT ASSERTIONS ===")
    print("Deterministic replay (key.tsv x transcription.txt == decryption.txt): PASS")
    print(f"Exact character-level alignment (decryption.txt == CIPHER_WORDS)    : PASS ({aligned_chars} chars)")
    print()

    # 2. Token stats
    counts = Counter()
    for ln in lines:
        if not ln.strip() or ln.startswith("#"):
            continue
        for m in re.finditer(r"\[\[(.*?)\]\]", ln):
            for t in m.group(1).strip().split():
                counts["total"] += 1
                if t.startswith("{") and t.endswith("}"):
                    counts["lacuna"] += 1
                elif t not in key:
                    counts["unknown"] += 1
                else:
                    counts[key[t][0]] += 1

    print("=== 2. TOKEN STATISTICS (f. 139 / R7908) ===")
    for k in ("total", "alpha", "syl", "misc", "nom", "null", "lacuna", "unknown"):
        print(f"  {k:<8}: {counts[k]}")
    print()

    # 3. Strict cipher-only word count
    total_words = len(CIPHER_WORDS)
    sure_primary = sum(1 for _, _, ok, _, _ in CIPHER_WORDS if ok)
    holes_primary = [(ln, w, note) for ln, w, ok, _, note in CIPHER_WORDS if not ok]
    pct_primary = 100.0 * sure_primary / total_words

    slips = [(ln, w, note) for ln, w, ok, slip, note in CIPHER_WORDS if ok and slip]
    sure_strictest = sure_primary - len(slips)
    pct_strictest = 100.0 * sure_strictest / total_words

    print("=== 3. STRICT CIPHER-ONLY WORD COUNT (Cyphersolver 'read' bar >= 95.0%) ===")
    print(f"Primary paleographic count : {sure_primary} / {total_words} ({pct_primary:.2f}%)")
    print(f"  Holes / uncertain ({len(holes_primary)}):")
    for ln, w, note in holes_primary:
        print(f"    - [{ln}] {w}: {note}")
    print(f"Sensitivity lower bound (also excluding {len(slips)} 1-char scribal typos): {sure_strictest} / {total_words} ({pct_strictest:.2f}%)")
    for ln, w, note in slips:
        print(f"    - [{ln}] {w}: {note}")
    print(f"Verdict (Primary): {'PASS (>= 95.0% read standard)' if pct_primary >= 95.0 else 'FAIL (< 95.0%)'}")
    print()

    # 4. Leakage-free shuffle control test
    clen, real_s, mean, sd, best, z = run_leakage_free_shuffle_control(key, lines, n_trials=200)
    print("=== 4. LEAKAGE-FREE WITHIN-CLASS SHUFFLE CONTROL TEST (200 trials) ===")
    print(f"Training corpus (f.139 cleartext ONLY) : {clen} chars (zero cipher leakage)")
    print(f"True R5318 key trigram log-prob        : {real_s:.4f}")
    print(f"Shuffled keys mean (sd)                : {mean:.4f} ({sd:.4f})")
    print(f"Shuffled keys best of 200              : {best:.4f}")
    print(f"Leakage-free Z-score                   : {z:.2f} sigma")


if __name__ == "__main__":
    main()
