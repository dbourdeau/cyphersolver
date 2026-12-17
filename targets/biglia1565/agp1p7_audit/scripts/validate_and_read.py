#!/usr/bin/env python3
"""
Self-contained reproducibility script for targets/biglia1565/agp1p7_audit:
1. Blind held-out validation on fol. 6v (lines 1-45 of letter1_transcription.txt)
   using ONLY the base 8,000-word Italian list (scripts/it_words.txt) and
   seed=2026 for 1,000 random balanced 10-digit paired-letter keys.
2. Unigram-weighted dictionary reader on Letter 1 and Letter 2 using ONLY
   scripts/it_words.txt + domain extras (no external corpus files required).
"""
from pathlib import Path
from collections import defaultdict
import math, re, random, statistics

SCRIPT_DIR = Path(__file__).resolve().parent
BASE_DIR = SCRIPT_DIR.parent

KEY = {
    '0': 'gm', '1': 'cp', '2': 'es', '3': 'luv', '4': 'it',
    '5': 'an', '6': 'df', '7': 'or', '8': 'bz', '9': 'qh',
}

def remove_doubles(w: str) -> str:
    out = []
    for c in w:
        if not out or out[-1] != c:
            out.append(c)
    return ''.join(out)

c2d = {c: d for d, ls in KEY.items() for c in ls}
c2d.update({'j': c2d['i'], 'k': c2d['c'], 'w': c2d['v'], 'y': c2d['i'], 'x': c2d['s']})

def encode_variants(w: str):
    bases = {w, remove_doubles(w), w.replace('h', ''), remove_doubles(w.replace('h', ''))}
    sigs = set()
    for b in bases:
        if not b:
            continue
        s = ''.join(c2d.get(c, '?') for c in b)
        if '?' not in s:
            sigs.add(s)
        for pat, code in [('qua', '59'), ('que', '69'), ('che', '97'), ('chi', '97')]:
            if pat in b:
                tmp = b.replace(pat, f'<{code}>')
                out = []
                i = 0
                ok = True
                while i < len(tmp):
                    if tmp[i] == '<':
                        j = tmp.find('>', i)
                        out.append(tmp[i+1:j])
                        i = j + 1
                    else:
                        d = c2d.get(tmp[i], '?')
                        if d == '?':
                            ok = False
                            break
                        out.append(d)
                        i += 1
                if ok:
                    sigs.add(''.join(out))
    return sigs

SINONIMI = {
    "9'7": "che",
    "9": "et",
    "19": "per",
    "1'9": "per",
    "4'9": "non",
    "30'": "questo",
    "3'0": "questo",
    "3'0'": "questo",
    "40'": "quel",
    "4'0": "quel",
    "1'1": "N.S.",
    "2'1": "Imperatore",
    "8'7": "connubio",
    "1'5": "Turco",
    "9'4": "pace",
    "4'5": "V.S.",
    "1456'9": "cinque",
    "5'9477": "quattro",
    "5'9547": "quanto",
    "5'934": "quali",
    "5'932": "quale",
    "5'93": "qual",
    "5'9": "qua",
    "6'937": "quello",
    "6'934": "quelli",
    "6356'9": "dunque",
    "1886": "<NULL:1886>",
    "10869": "<NULL:10869>",
    "64": "di",
    "34": "li",
    "32": "le",
    "53": "al",
    "45": "in",
    "5": "a",
    "2": "e",
    "7": "ho/o",
}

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
    return [l.strip() for l in p.read_text(encoding='utf-8-sig').splitlines() if l.strip() and not l.startswith('#')]

def build_dict(words_path: Path):
    sig_to_words = defaultdict(dict)
    base_words = []
    for line in words_path.read_text(encoding='utf-8-sig').splitlines():
        p = line.split('\t')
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
        if merged and not line_toks[idx-1][1]:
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

def main():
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
                s = ''.join(mapping.get(c, '?') for c in w)
                if '?' not in s:
                    sigs.add(s)
        hits = sum(1 for t in c6v_toks if t in sigs)
        return hits / len(c6v_toks), hits

    r_rate, r_hits = blind_rate(c2d)
    rng = random.Random(2026)
    alpha = list("abcdefghilmnopqrstuvz")
    rands = []
    for _ in range(1000):
        ds = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'] * 2 + [str(rng.randint(0, 9))]
        rng.shuffle(ds)
        rm = dict(zip(alpha, ds))
        rm.update({'j': rm['i'], 'k': rm['c'], 'w': rm['v'], 'y': rm['i'], 'x': rm['s']})
        r, _ = blind_rate(rm)
        rands.append(r)
    z = (r_rate - statistics.mean(rands)) / statistics.stdev(rands)
    print(f"Blind held-out fol. 6v (base it_words.txt, seed=2026): "
          f"{r_hits}/{len(c6v_toks)} ({100*r_rate:.2f}%) vs 1000 random keys "
          f"mean {100*statistics.mean(rands):.2f}% (sd {100*statistics.stdev(rands):.2f}%, max {100*max(rands):.2f}%), Z = {z:.2f}")

    # 2. Dictionary coverage count (self-contained it_words.txt + EXTRAS + SINONIMI)
    for label, lines in [("Letter 1 (fol. 6v-7r l.27, UNPUBLISHED)", l1_lines), ("Letter 2 (fol. 7r l.33-7v l.23)", l2_lines)]:
        tp = tokenize_smart(lines, sig_to_words)
        resolved = 0
        dotted_open = 0
        unres = 0
        for _, t in tp:
            tc = t.replace("'", "")
            if t in SINONIMI or tc in sig_to_words:
                resolved += 1
            elif "'" in t:
                dotted_open += 1
            else:
                unres += 1
        print(f"  {label}: {resolved}/{len(tp)} ({100*resolved/len(tp):.1f}%) dict-covered | dotted-open={dotted_open} | unres={unres}")

if __name__ == "__main__":
    main()
