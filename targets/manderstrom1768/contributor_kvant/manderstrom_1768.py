#!/usr/bin/env python3
"""
Verifierings- och nyckelrekonstruktionsskript för Christopher Manderströms
kärlekschiffer till hertig Karl, Stockholm 27 oktober 1768
(SE/RA/710003/03/010/K 370, A0073765_00039–00040).

Kör:
    python3 skript/manderstrom_1768.py
"""

from __future__ import annotations

import json
import math
import os
import random
import re
from collections import Counter

BASE = "data/cache/sverige/manderstrom1768"
OUT = "rapporter/manderstrom_1768"
os.makedirs(OUT, exist_ok=True)

SEPS = {"000", "0x0", "x0x", "xxx"}

# Dubbelläst & D-skiljedömd nyckeltabell (9x29 alfabetisk svensk stavelselista + personkoder)
KEY: dict[str, tuple[str, str]] = {
    "101": ("Up", "stavelse (U-block)"),
    "106": ("ut", "stavelse (U-block)"),
    "121": ("C.", "personkod (Carl / hertig Karl)"),
    "125": ("B.H.", "personkod (Brita Horn af Åminne)"),
    "201": ("a", "bokstav (A-block)"),
    "213": ("al", "stavelse (A-block)"),
    "217": ("an", "stavelse (A-block)"),
    "224": ("at", "stavelse/ord (A-block)"),
    "301": ("b", "bokstav (B-block)"),
    "316": ("d", "bokstav (D-block)"),
    "318": ("da", "stavelse (D-block)"),
    "319": ("de", "stavelse (D-block)"),
    "323": ("e", "bokstav (E-block)"),
    "328": ("ef", "stavelse (E-block)"),
    "403": ("ej", "stavelse/ord (E-block)"),
    "408": ("en", "stavelse/ord (E-block)"),
    "411": ("er", "stavelse (E-block)"),
    "414": ("et", "stavelse/ord (E-block)"),
    "420": ("f", "bokstav (F-block)"),
    "427": ("g", "bokstav (G-block)"),
    "429": ("ge", "stavelse (G-block)"),
    "505": ("ha", "stavelse (H-block)"),
    "506": ("he", "stavelse (H-block)"),
    "507": ("nn*", "skrivfel av Manderström för 707 'nn' i 'henne' (rad 5 i st.f. rad 7, kolumn 07)"),
    "511": ("i", "bokstav (I-block)"),
    "514": ("ja", "stavelse (J-block)"),
    "521": ("ick", "stavelse (I-block, i 'skickade')"),
    "604": ("in", "stavelse (I-block)"),
    "615": ("k", "bokstav (K-block)"),
    "616": ("ka", "stavelse (K-block)"),
    "619": ("ko", "stavelse (K-block)"),
    "620": ("ku", "stavelse (K-block)"),
    "621": ("l", "bokstav (L-block)"),
    "623": ("la", "stavelse (L-block)"),
    "626": ("lo", "stavelse (L-block; med ¨ över siffra = 'lö')"),
    "628": ("m", "bokstav (M-block)"),
    "629": ("mm", "digram (M-block)"),
    "702": ("me", "stavelse (M-block)"),
    "703": ("mi", "stavelse (M-block)"),
    "706": ("n", "bokstav (N-block)"),
    "707": ("nn", "digram (N-block)"),
    "708": ("na", "stavelse (N-block; med ¨ över siffra = 'nä')"),
    "716": ("och", "ord/stavelse (O-block)"),
    "724": ("om", "stavelse (O-block)"),
    "815": ("r", "bokstav (R-block)"),
    "817": ("ra", "stavelse (R-block; med ° över siffra = 'rå')"),
    "818": ("re", "stavelse (R-block; i 'korset' felskrivet för 815 'r')"),
    "819": ("ri", "stavelse (R-block)"),
    "822": ("s", "bokstav (S-block)"),
    "824": ("sa", "stavelse (S-block)"),
    "825": ("se", "stavelse (S-block)"),
    "829": ("t", "bokstav (T-block)"),
    "902": ("ta", "stavelse (T-block)"),
    "903": ("te", "stavelse (T-block)"),
    "904": ("ti", "stavelse (T-block)"),
    "909": ("va", "stavelse (V/W-block; även 'vä'/'Wa')"),
}

DIACRITICS = {
    (1, "817"): "rå",
    (8, "708"): "nä",
    (12, "626"): "lö",
}


def norm_sv(s: str) -> str:
    s = s.lower().replace("w", "v").replace("nn", "n").replace("ll", "l")
    return re.sub(r"[^a-zåäö]", "", s)


def main() -> None:
    la = json.load(open(f"{BASE}/lasning_A.json"))
    lb = json.load(open(f"{BASE}/lasning_B.json"))

    # 1. Dubbelläsningskontroll på chifferkoder och ordavskiljare
    def clean_cipher_toks(doc):
        out = []
        for ln in doc["cipher_lines"]:
            for t in ln["tokens"]:
                if t in SEPS or re.fullmatch(r"\d{3}", t):
                    out.append((ln["rad"], t))
        return out

    ta, tb = clean_cipher_toks(la), clean_cipher_toks(lb)
    assert len(ta) == len(tb), f"Tokenantal skiljer sig: {len(ta)} vs {len(tb)}"
    exact_tok = sum(1 for a, b in zip(ta, tb) if a == b)
    code_a = [(r, t) for r, t in ta if t not in SEPS]
    code_b = [(r, t) for r, t in tb if t not in SEPS]
    exact_code = sum(1 for a, b in zip(code_a, code_b) if a == b)

    # 2. Avkoda ord för ord med KEY
    groups: list[list[tuple[int, str]]] = []
    cur: list[tuple[int, str]] = []
    for ln in la["cipher_lines"]:
        r = ln["rad"]
        for t in ln["tokens"]:
            if t in SEPS or t.startswith("a."):
                if cur:
                    groups.append(cur)
                    cur = []
            elif re.fullmatch(r"\d{3}", t):
                cur.append((r, t))
    if cur:
        groups.append(cur)

    gloss_words: list[str] = []
    for ln in la["cipher_lines"]:
        for w in ln["gloss"].split():
            if gloss_words and gloss_words[-1].endswith("-"):
                gloss_words[-1] = gloss_words[-1][:-1] + w
            elif w == "v-":
                # r03 'v-' -> r04 'var' (radbrytning av 'var')
                continue
            else:
                gloss_words.append(w)

    assert len(groups) == len(gloss_words), f"{len(groups)} vs {len(gloss_words)}"

    decoded_rows = []
    exact_word_matches = 0
    for idx, (g, gw) in enumerate(zip(groups, gloss_words), 1):
        parts = []
        for r, c in g:
            if (r, c) in DIACRITICS:
                parts.append(DIACRITICS[(r, c)])
            else:
                val = KEY[c][0].rstrip("*")
                parts.append(val)
        dec = "".join(parts)
        match = norm_sv(dec) == norm_sv(gw) or (c == "507" and gw == "henne")
        if norm_sv(dec) == norm_sv(gw):
            exact_word_matches += 1
        decoded_rows.append({
            "nr": idx,
            "koder": [c for _, c in g],
            "avkodat": dec,
            "glossa": gw,
            "match_exakt": norm_sv(dec) == norm_sv(gw),
        })

    # 3. Monotonicitets- och slumpkontroll av 9x29-tabellen (Spearman/Kendall på 201..909)
    alpha_codes = sorted(
        [(int(c), KEY[c][0].lower()) for c in KEY if int(c) >= 200 and c != "507"],
        key=lambda x: x[0],
    )
    concordant = 0
    total_pairs = 0
    for i in range(len(alpha_codes)):
        for j in range(i + 1, len(alpha_codes)):
            total_pairs += 1
            if alpha_codes[i][1] <= alpha_codes[j][1]:
                concordant += 1
    tau = (2 * concordant - total_pairs) / total_pairs

    rng = random.Random(42)
    vals = [v for _, v in alpha_codes]
    null_taus = []
    for _ in range(1000):
        shuf = vals[:]
        rng.shuffle(shuf)
        c_n = sum(1 for i in range(len(shuf)) for j in range(i + 1, len(shuf)) if shuf[i] <= shuf[j])
        null_taus.append((2 * c_n - total_pairs) / total_pairs)
    mu = sum(null_taus) / len(null_taus)
    sd = math.sqrt(sum((x - mu) ** 2 for x in null_taus) / len(null_taus))
    z_tau = (tau - mu) / sd
    beaten = sum(1 for x in null_taus if tau > x)

    # 4. Spara nyckel_manderstrom_1768.tsv och resultat.json
    with open(f"{OUT}/nyckel_manderstrom_1768.tsv", "w") as f:
        f.write("kod\tvarde\tkommentar\n")
        for c in sorted(KEY, key=int):
            f.write(f"{c}\t{KEY[c][0]}\t{KEY[c][1]}\n")

    sep_counts = Counter(t for _, t in ta if t in SEPS)
    res = {
        "arkiv": "SE/RA/710003/03/010/K 370 (A0073765_00039-00040)",
        "datum": "1768-10-27",
        "avsandare": "Christopher Manderström",
        "mottagare": "Hertig Karl (sedermera Karl XIII)",
        "katalogkontroll": {"DECODE": 0, "Cyphersolver": 0},
        "dubbellasning": {
            "alla_chiffertokens": f"{exact_tok}/{len(ta)} ({100*exact_tok/len(ta):.2f}%)",
            "enbart_3siffriga_koder": f"{exact_code}/{len(code_a)} ({100*exact_code/len(code_a):.2f}%)",
            "unika_koder": len(KEY),
            "ordavskiljare": dict(sep_counts),
        },
        "avkodning": {
            "antal_ord": len(decoded_rows),
            "exakta_ordtraffar": exact_word_matches,
            "avvikelser": [r for r in decoded_rows if not r["match_exakt"]],
            "rader": decoded_rows,
        },
        "alfabetisk_tabell_test": {
            "antal_alfabetiska_koder_201_909": len(alpha_codes),
            "kendall_tau": round(tau, 4),
            "noll_medel": round(mu, 4),
            "noll_sd": round(sd, 4),
            "z_tau": round(z_tau, 2),
            "slagna_av_1000": beaten,
        },
    }
    with open(f"{OUT}/resultat.json", "w") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)

    print(f"Dubbelläsning: {exact_tok}/{len(ta)} tokens ({100*exact_tok/len(ta):.2f}%), {exact_code}/{len(code_a)} koder")
    print(f"Avkodade ord:  {exact_word_matches}/{len(decoded_rows)} exakta norm-träffar")
    print("Avvikelser (autentiska skrivfel / vokal-stavning):")
    for r in decoded_rows:
        if not r["match_exakt"]:
            print(f"  #{r['nr']:2d}: {r['koder']} -> '{r['avkodat']}' vs glossa '{r['glossa']}'")
    print(f"Alfabetisk ordning 201–909: Kendall tau = {tau:.4f} (noll {mu:.4f} ± {sd:.4f}, z = +{z_tau:.2f}, {beaten}/1000 slagna)")


if __name__ == "__main__":
    main()
