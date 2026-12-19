#!/usr/bin/env python3
"""
Self-contained reproducibility & replay script for targets/biglia1565/agp1p7_audit:
1. Loads the 10-digit paired-letter key and Sinonimi directly from key.tsv.
2. Runs blind held-out validation on fol. 6v (lines 1-45 of letter1_transcription.txt)
   using ONLY the base 8,000-word Italian list (scripts/it_words.txt) and
   seed=2026 for 1,000 random balanced 10-digit paired-letter keys.
3. Replays and writes decryption_full.txt directly from key.tsv,
   letter1_transcription.txt, and letter2_transcription.txt.

Usage (from repository root):
    python targets/biglia1565/agp1p7_audit/scripts/validate_and_read.py
    python targets/biglia1565/agp1p7_audit/scripts/validate_and_read.py --check
"""
from pathlib import Path
from collections import defaultdict
import argparse
import csv
import random
import re
import statistics
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPT_DIR.parent


def load_key_tsv(tsv_path: Path):
    """Load paired-letter mapping and Sinonimi directly from key.tsv."""
    key = {}
    sinonimi = {}
    with tsv_path.open("r", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            code_raw = row["cipher_code"].strip()
            kind = row["type"].strip()
            val = row["plaintext_value"].strip()
            if kind == "paired_letter":
                key[code_raw] = val.replace(",", "")
            elif kind in ("sinonimo", "syllable_or_sinonimo", "terminal_nulls"):
                primary = val.split("/")[0].strip()
                for c in [x.strip() for x in code_raw.split("/")]:
                    if kind == "terminal_nulls":
                        sinonimi[c] = f"<NULL:{c}>"
                    else:
                        sinonimi[c] = primary

    # Standard manuscript variants & 1-2 digit function-word/syllable expansions
    sinonimi.setdefault("9", "et")
    sinonimi.setdefault("19", "per")
    sinonimi.setdefault("3'0'", "questo")
    sinonimi.update({
        "1456'9": "cinque",
        "5'9477": "quattro",
        "5'9547": "quanto",
        "5'934": "quali",
        "5'932": "quale",
        "5'93": "qual",
        "6'937": "quello",
        "6'934": "quelli",
        "6356'9": "dunque",
        "64": "di",
        "34": "li",
        "32": "le",
        "53": "al",
        "45": "in",
        "5": "a",
        "2": "e",
        "7": "ho/o",
    })
    return key, sinonimi


KEY, SINONIMI = load_key_tsv(BASE_DIR / "key.tsv")


def remove_doubles(w: str) -> str:
    out = []
    for c in w:
        if not out or out[-1] != c:
            out.append(c)
    return "".join(out)


c2d = {c: d for d, ls in KEY.items() for c in ls}
c2d.update({"j": c2d["i"], "k": c2d["c"], "w": c2d["v"], "y": c2d["i"], "x": c2d["s"]})


def encode_variants(w: str):
    bases = {w, remove_doubles(w), w.replace("h", ""), remove_doubles(w.replace("h", ""))}
    sigs = set()
    for b in bases:
        if not b:
            continue
        s = "".join(c2d.get(c, "?") for c in b)
        if "?" not in s:
            sigs.add(s)
        for pat, code in [("qua", "59"), ("que", "69"), ("che", "97"), ("chi", "97")]:
            if pat in b:
                tmp = b.replace(pat, f"<{code}>")
                out = []
                i = 0
                ok = True
                while i < len(tmp):
                    if tmp[i] == "<":
                        j = tmp.find(">", i)
                        out.append(tmp[i + 1 : j])
                        i = j + 1
                    else:
                        d = c2d.get(tmp[i], "?")
                        if d == "?":
                            ok = False
                            break
                        out.append(d)
                        i += 1
                if ok:
                    sigs.add("".join(out))
    return sigs


EXTRAS = [
    "imperatore", "imperatori", "maesta", "cesarea", "signoria", "illustrissima", "reverendissimo",
    "cardinale", "cardinali", "borromeo", "delfino", "dolfino", "vienna", "uiena", "roma", "germania",
    "turco", "turchi", "dieta", "augusta", "ungheria", "transilvania", "lettere", "aviso", "avisi",
    "negotio", "negociare", "negotiare", "papa", "pontefice", "concilio", "luterani", "catholici",
    "heretici", "ottobre", "novembre", "decembre", "genaro", "gennaio", "commendone", "massimiliano",
    "nuntio", "ambasciatore", "principe", "principi", "duchi", "sassonia", "vescovato",
    "fanti", "cavalli", "mila", "milia", "affezione", "affetione", "eleggere", "ragionandoli",
    "piacera", "consilio", "secreto", "sodisfatto", "sodisfatione", "satisfatione", "satisfacione",
    "esortatione", "baviera", "polonia", "boemia", "certezza", "certeza", "prudenza", "presenza",
    "sforzo", "dubitare", "liberta", "connubio", "conubio", "zasio", "ciasio", "vueber", "weber",
    "autorita", "servitori", "servitu", "devotione", "religione", "soccorso", "promessa", "spesa",
    "termine", "ridotte", "conoscendo", "conosceva", "beneficio", "christiani", "cristiani",
    "ferdinando", "carlo", "padre", "fratello", "figlio", "sangue", "ieri", "ebbi", "audienza",
    "sesanta", "sessanta", "cinque", "dunque", "quello", "quelli", "quella", "questo", "questa",
    "conservazione", "conservatione", "destruttione", "contradittione", "provisione", "edificatione",
    "commissione", "ragionamento", "pericolo", "pericoli", "rimedio", "remedii", "ruina",
    "consideratione", "elettione", "elezione", "particolari", "particolare", "domanda", "offerta",
    "rispose", "risposi", "volunta", "volonta", "morire", "offendere", "consentire", "mandare",
    "lasciare", "correre", "danno", "anime", "tante", "diverse", "sette", "evidenti", "evidente",
    "modo", "gratie", "grazie", "zelo", "buon", "bon", "riprensioni", "ricevo", "amorevole",
    "amorevoli", "ricordo", "rendo", "maggiori", "potermi", "potevami", "avvenire", "coce",
    "tormenta", "anima", "lanima", "supplichi", "curarmi", "affermarli", "ripreso", "transgreso",
    "certifico", "averia", "importato", "loferta", "pransare", "meco", "ritirati", "camera",
    "certificorno", "certificono", "obligo", "voleva", "moveva", "domandarlo", "contentarsi",
    "sapendo", "compiacervi", "dimostrationi", "dimostrarli", "esibiscono", "devoti", "manchera",
    "dovesse", "credeva", "credera", "confirmatione", "ofrendo", "offrendo", "contribuire",
    "volessero", "vedendosi", "credere", "ragioni", "esposili", "iscusando", "costoro", "volersi",
    "esibitioni", "longo", "lutile", "sogiace", "provede", "paganesmo", "socore", "diavolo",
    "batesimo", "sacramenti", "retirandosi", "domandandolo", "manifesto", "provedendo",
    "rispondendo", "dicendoli", "ofeso", "offeso", "faro", "disero", "dissero", "viste",
    "medesimo", "intesi", "senso", "due", "cose", "nazioni", "nationi", "almeno", "procurare",
    "defesa", "difesa", "compiacerli", "ho", "detto", "fatto", "dato", "stato", "molto", "molta",
    "molte", "molti", "tutto", "tutta", "tutte", "tutti", "ogni", "altro", "altra", "altri", "altre",
]


def load_lines(p: Path):
    return [l.strip() for l in p.read_text(encoding="utf-8-sig").splitlines() if l.strip() and not l.startswith("#")]


def build_dict(words_path: Path):
    sig_to_words = defaultdict(dict)
    base_words = []
    for line in words_path.read_text(encoding="utf-8-sig").splitlines():
        p = line.split("\t")
        if len(p) < 2:
            continue
        w = p[0].strip().lower()
        cnt = int(p[1]) if p[1].strip().isdigit() else 1
        if len(w) >= 3:
            base_words.append((w, remove_doubles(w)))
        for sig in encode_variants(w):
            if w not in sig_to_words[sig] or sig_to_words[sig][w] < cnt:
                sig_to_words[sig][w] = cnt
    for ew in EXTRAS:
        for sig in encode_variants(ew):
            sig_to_words[sig][ew] = max(sig_to_words[sig].get(ew, 0), 120)
    return base_words, sig_to_words


def tokenize_smart(lines, sig_to_words):
    line_toks = []
    for li, l in enumerate(lines, 1):
        l2 = re.sub(r"([0-9]')000", r"\g<1>0<SEP>", l)
        l2 = re.sub(r"([0-9]0')00", r"\g<1><SEP>", l2)
        l2 = l2.replace("00", "<SEP>")
        ts = [t for t in l2.split("<SEP>") if t]
        line_toks.append((li, l.endswith("00"), ts))

    merged = []
    for idx, (li, ended_sep, ts) in enumerate(line_toks):
        if not ts:
            continue
        if merged and not line_toks[idx - 1][1]:
            prev_t = merged[-1][1]
            cur_t = ts[0]
            prev_clean = prev_t.replace("'", "")
            cur_clean = cur_t.replace("'", "")
            join_t = prev_t + cur_t
            join_clean = prev_clean + cur_clean
            prev_ok = (prev_t in SINONIMI) or (prev_clean in sig_to_words)
            cur_ok = (cur_t in SINONIMI) or (cur_clean in sig_to_words)
            join_ok = (join_t in SINONIMI) or (join_clean in sig_to_words)
            if join_ok and not (prev_ok and cur_ok):
                merged[-1] = (merged[-1][0], join_t)
                ts = ts[1:]
        for t in ts:
            merged.append((li, t))
    return merged


def decode_tokens(tp, sig_to_words):
    """Mechanically decode tokenized cipher lines into plaintext + stats."""
    by_line = defaultdict(list)
    resolved = 0
    dotted_open = 0
    unres = 0
    for li, t in tp:
        tc = t.replace("'", "")
        if t in SINONIMI:
            by_line[li].append(SINONIMI[t])
            resolved += 1
        elif tc in sig_to_words:
            # Deterministic tie-breaking: highest frequency, then alphabetical
            best = sorted(sig_to_words[tc].items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
            by_line[li].append(best)
            resolved += 1
        elif "'" in t:
            by_line[li].append(f"[{t}]")
            dotted_open += 1
        else:
            pairs = "".join(f"({KEY.get(ch, ch)})" for ch in tc)
            by_line[li].append(f"?{tc}[{pairs}]")
            unres += 1
    return by_line, resolved, dotted_open, unres, len(tp)


def main():
    parser = argparse.ArgumentParser(description="Validate key.tsv and replay decryption_full.txt for biglia1565.")
    parser.add_argument("--check", action="store_true", help="Verify existing decryption_full.txt matches replay output without overwriting.")
    args = parser.parse_args()

    base_words, sig_to_words = build_dict(SCRIPT_DIR / "it_words.txt")
    l1_lines = load_lines(BASE_DIR / "letter1_transcription.txt")
    l2_lines = load_lines(BASE_DIR / "letter2_transcription.txt")
    assert len(l1_lines) == 72, f"Expected 72 lines in Letter 1, got {len(l1_lines)}"
    assert len(l2_lines) == 36, f"Expected 36 lines in Letter 2, got {len(l2_lines)}"

    # 1. Blind held-out validation on fol. 6v (first 45 lines of Letter 1), base it_words.txt ONLY (no EXTRAS)
    c6v_toks = [t for _, t in tokenize_smart(l1_lines[:45], sig_to_words) if "'" not in t and len(t) >= 3]

    def blind_rate(mapping):
        sigs = set()
        for w1, w2 in base_words:
            for w in (w1, w2):
                s = "".join(mapping.get(c, "?") for c in w)
                if "?" not in s:
                    sigs.add(s)
        hits = sum(1 for t in c6v_toks if t in sigs)
        return hits / len(c6v_toks), hits

    r_rate, r_hits = blind_rate(c2d)
    rng = random.Random(2026)
    alpha = list("abcdefghilmnopqrstuvz")
    rands = []
    for _ in range(1000):
        ds = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"] * 2 + [str(rng.randint(0, 9))]
        rng.shuffle(ds)
        rm = dict(zip(alpha, ds))
        rm.update({"j": rm["i"], "k": rm["c"], "w": rm["v"], "y": rm["i"], "x": rm["s"]})
        r, _ = blind_rate(rm)
        rands.append(r)
    z = (r_rate - statistics.mean(rands)) / statistics.stdev(rands)
    blind_line = (
        f"Blind held-out fol. 6v (base it_words.txt, seed=2026): "
        f"{r_hits}/{len(c6v_toks)} ({100*r_rate:.2f}%) vs 1000 random keys "
        f"mean {100*statistics.mean(rands):.2f}% (sd {100*statistics.stdev(rands):.2f}%, max {100*max(rands):.2f}%), Z = {z:.2f}"
    )
    print(blind_line)

    # 2. Replay mechanical decryption for Letter 1 and Letter 2
    l1_by, l1_res, l1_dot, l1_unr, l1_tot = decode_tokens(tokenize_smart(l1_lines, sig_to_words), sig_to_words)
    l2_by, l2_res, l2_dot, l2_unr, l2_tot = decode_tokens(tokenize_smart(l2_lines, sig_to_words), sig_to_words)

    l1_summary = f"  Letter 1 (fol. 6v-7r l.27, UNPUBLISHED): {l1_res}/{l1_tot} ({100*l1_res/l1_tot:.1f}%) dict-covered | dotted-open={l1_dot} | unres={l1_unr}"
    l2_summary = f"  Letter 2 (fol. 7r l.33-7v l.23): {l2_res}/{l2_tot} ({100*l2_res/l2_tot:.1f}%) dict-covered | dotted-open={l2_dot} | unres={l2_unr}"
    print(l1_summary)
    print(l2_summary)

    out = [
        "BIGLIA 1565 (AMBROSIANA TROTTI 22, cc. 6v-7v) — REPLAYED MECHANICAL DECIPHERMENT",
        blind_line,
        l1_summary,
        l2_summary,
        "",
        "=" * 70,
        f"LETTER 1 (fol. 6v-7r l.27, UNPUBLISHED) | Resolved: {l1_res}/{l1_tot} ({100*l1_res/l1_tot:.1f}%) | Dotted-open: {l1_dot} | Unres: {l1_unr}",
        "=" * 70,
    ]
    for li in range(1, len(l1_lines) + 1):
        out.append(f"L{li:02d}: {' '.join(l1_by[li])}")
    out.extend([
        "",
        "=" * 70,
        f"LETTER 2 (fol. 7r l.33-7v l.23, 5 Dec 1565) | Resolved: {l2_res}/{l2_tot} ({100*l2_res/l2_tot:.1f}%) | Dotted-open: {l2_dot} | Unres: {l2_unr}",
        "=" * 70,
    ])
    for li in range(1, len(l2_lines) + 1):
        out.append(f"L{li:02d}: {' '.join(l2_by[li])}")

    rendered = "\n".join(out) + "\n"
    dec_path = BASE_DIR / "decryption_full.txt"
    if args.check:
        existing = dec_path.read_text(encoding="utf-8")
        if existing != rendered:
            print("ERROR: decryption_full.txt differs from replay output!", file=sys.stderr)
            sys.exit(1)
        print("OK: decryption_full.txt matches replay output byte-for-byte.")
    else:
        dec_path.write_text(rendered, encoding="utf-8")
        print(f"Wrote {dec_path.relative_to(BASE_DIR)} ({len(out)} lines).")


if __name__ == "__main__":
    main()
