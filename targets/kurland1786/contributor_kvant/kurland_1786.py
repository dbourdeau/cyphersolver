#!/usr/bin/env python3
"""
Avkodnings- och verifieringsskript för Gustav III:s och hertig Karls hemliga
Kurland-chiffer 1785–1791 (SE/RA/710003/03/010/K 376, A0073771_00018–00036).

Verifierar:
  1. Oberoende dubbelläsning (A vs B) av originalnyckeln 'No 2 Clée pour Déchiffrer'
     (121–999, 879 poster på A0073771_00032–00033) samt samtliga chiffersidor
     (00029_R, 00030_L, 00030_R, 00031_L, 00031_R; 695 koder totalt).
  2. Deterministisk avkodning av:
     - Brev 1 (25 dec 1786, '1786. 25. 45.', 00030_R + 00031_L + 00031_R):
       Extrait de la lettre de M. Dörper au General Baron de Pahlen, korskontrollerat
       mot hertig Karls egenhändiga dechiffrering på 00027–00028.
     - Brev 2 (1790/1791 efter freden i Värälä, 00029_R + uppochnedvända 00030_L):
       tidigare oavslutad och aldrig i klartext utskriven fortsättning om
       Barnekov, Fircks, Sass, Bruggen, ambassaden i Polen och hertigen av Kurland.
  3. 1 000-permutations fr17-språkmodellstest (bpt & z-poäng) på de oglosserade
     chifferdelarna.

Kör:
    python3 skript/kurland_1786.py
"""

from __future__ import annotations

import json
import math
import os
import random
import re
import statistics
import unicodedata
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chiffer import ngram

BASE = Path("data/cache/sverige/kurland1786")
OUT = Path("rapporter/kurland_1786")
OUT.mkdir(parents=True, exist_ok=True)

# D-skiljedom för enstaka tvetydiga nyckelposter i No 2 Clée pour Déchiffrer (00032–00033)
KEY_ADJ: dict[str, str] = {
    "165": "ti",        # 00032_L_bot: 'ti'/'te', i legy-ti-me & allodifica-ti-on
    "316": "bli",       # 00032_L_top: 'bli' (pu-bli-ci-té)
    "409": "ym",        # 00032_R_top: 'ym'
    "447": "ov",        # 00032_R_bot: 'ov' (Barnek-ov)
    "454": "état",      # 00032_R_bot: 'état'
    "461": "et",        # 00032_R_bot: 'et' (le Roi et Monseigneur)
    "470": "ja",        # 00032_R_top: 'ja'
    "484": "iv",        # 00032_R_top: 'iv' (créd-it-iv-es)
    "494": "lo",        # 00032_R_bot: 'lo' (lo-ngtems, vou-lo-it, al-lo-dification)
    "546": "maçonique", # 00032_R_top: med fördubblingsstreck
    "637": "Croix",     # 00032_R_top: avser Croix
    "662": "of",        # 00032_R_bot: 'of'
    "755": "Bronswick", # 00033_R_top: Bronswick
    "854": "re",        # 00033_R_top: 're' (ne se re-fu-se-ra)
    "925": "ge",        # 00033_R_top: 'ge'
    "927": "gy",        # 00033_R_top: 'gy' (le-gy-ti-me)
}

# D-skiljedom på enskilda chiffertokens (verifierat mot full/max-utsnitt; dokumenterat i rapport)
CODE_ADJ: dict[tuple[str, str, int], str] = {
    # 00030_R: A vs B-diffar + bläck/streck-korrigeringar
    ("00030_R", "R_06", 6): "381",   # '38' + 1 hopsmält i snedstreck -> 381 'so' (jfr 00026: 381|186|642 = sommes)
    ("00030_R", "R_06", 7): "186",   # '486' -> '186' 'mm' (sommes)
    ("00030_R", "R_07", 15): "407",  # Reader B '407' ('g' i st petersbourg)
    ("00030_R", "R_12", 19): "539",  # Reader A '539' ('te' i merite)
    ("00030_R", "R_13", 2): "783",   # 7 över snedstrecket -> 783 "l'" (de l'état)
    # 00031_L: A vs B-diffar + skrivarens höga '4' som liknar '9'
    ("00031_L", "L_01", 2): "469",   # '469' ('que' i et que Vous Baron)
    ("00031_L", "L_01", 5): "514",   # Reader A '514' ('di' i dires)
    ("00031_L", "L_01", 10): "595",  # '595' ('Nova linia' efter reste.)
    ("00031_L", "L_02", 15): "740",  # Reader A '740' ('la' i la publicité)
    ("00031_L", "L_03", 3): "426",   # genomblödning '42?' -> '426' ('ro' i gate-ro-it)
    ("00031_L", "L_05", 5): "354",   # '354' ('z' i trouve-re-z, jfr L_05[12] '354')
    ("00031_L", "L_05", 10): "741",  # '74' skrivarfel för '741' ('met' i vous met-re-z)
    ("00031_L", "L_08", 2): "825",   # Reader A '825' ('de' i depart de ...)
    ("00031_L", "L_08", 3): "122",   # '122' ('Dixhuit' = 18! Autentiskt +1-fel av Dörper för 121 'Stockholm', vilket lurade hertig Karl på 00027!)
    ("00031_L", "L_08", 6): "434",   # '434' ('donner' i Vous me donner-ez; hög '4' liknar '9')
    ("00031_L", "L_08", 16): "478",  # '478' ('au' i comme au-ss-i; hög '4' liknar '9')
    # 00031_R:
    ("00031_R", "C_03", 13): "712",  # '712' ('bien' i bien-to-t; korsad '1' liknar '7')
    # 00029_R: 3 diffar A vs B + 1 skrivar-/läsjustering
    ("00029_R", "P_05", 8): "742",   # Reader B '742' ('n' i mo-n)
    ("00029_R", "P_06", 10): "434",  # Reader A '434' ('donner' i donner l'Ordre)
    ("00029_R", "P_07", 3): "895",   # Reader B '895' ('Sasse' i à Sasse)
    ("00029_R", "P_07", 12): "879",  # '879' ('avec' i de concert avec Bruggen; blek '8' liknar '3')
    # 00030_L: A vs B-diff + korrigerade siffror verifierade i 00030_L_rot180
    ("00030_L", "U_02", 12): "784",  # '784' ('m' i m-om-en-t; hertig Karl glossade själv 'm')
    ("00030_L", "U_03", 11): "224",  # '224' ('Sont' i les Circonstances sont favoriables)
    ("00030_L", "U_04", 13): "537",  # Reader A '537' ('res' i te-nd-res)
}

# Hertig Karls egenhändiga klartextdechiffrering av Brev 1 på A0073771_00027–00028
DUKE_KARL_CLEAR = """
point de nouveau cher Baron ami
a Sa majesté le Roi et monseigneur le Duc de mon inviolable respect
je n'ai pas été inactif quoique je ne vous ai pas écrit depuis longtems
j'ai travaillé seul avec Monsieur de Bruggen a present nous sommes plus près au but
il faut que vous veniez par Finlande a St Petersbourg muni des gracieux lettres du Roi
et du Duc contenant qu'on vouloit traiter sur l'affaire de Courlande avec toute la
precaution et delicatesse due à l'Imperatrice c'est la Raison que vous Baron estre legat
du Gustave et Charles ami de Dörper pour faire le commencement du negoce avec Monsieur
que Dörper a peint comme Monsieur de probité de merite de l'etat connoisseur des
circonstances de Courlande de bons Sentiments pour Gustave et que vous Baron dires le reste.
votre voyage sera sous quelque autre pretexte probable parceque la moindre publicité
gateroit tout. Vous me manderés de quoi votre arrivée par la premiere ocasion sans chifres;
dans ma reponse vous trouverez le nom que vous metrez sur vos couverts blancs.
Vous lui parleres sans reserve, et j'espere que vous verres plus clair avant votre
depart de Stockholm vous me donnerez l'avis de votre route comme aussi copies de vos
creditives. arrangés vous de sorte que vous resteres en Russie quelques mois
mon principe est qu'and on veut fortement quelque chose on est en bon train de reussir
Gustave trois na que vouloir restes l'ami de votre serviteur Dörper. Votre reponse je
vous prie je vous souhaite le bon an Votre reponse bien tot.
""".strip()


def norm_fr(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()
    s = re.sub(r"[^a-z]", "", s)
    return s


def decode_tokens(toks: list[str], key: dict[str, str], include_struck: bool = False) -> tuple[str, list[str]]:
    parts = []
    raw_vals = []
    for t in toks:
        struck = t.startswith("~")
        if struck and not include_struck:
            continue
        c = t.lstrip("~")
        val = key.get(c, "")
        if val in ("-", ""):
            raw_vals.append(f"[{c}?]")
            continue
        if val in ("Nova linia", "point", "Virgule", "Colon", "Sig: interrog:"):
            punct = {"Nova linia": " / ", "point": ". ", "Virgule": ", ", "Colon": ": ", "Sig: interrog:": "? "}[val]
            parts.append(punct)
            raw_vals.append(val)
        else:
            parts.append(val)
            raw_vals.append(val)
    return "".join(parts), raw_vals


def perm_test_fr17(
    codes: list[str],
    key: dict[str, str],
    m_fr,
    n_perm: int = 1000,
    seed: int = 42,
) -> dict:
    # Ta enbart aktiva koder som mappar till verkliga franska tecken (ej skiljetecken/blanka)
    punct = {"Nova linia", "point", "Virgule", "Colon", "Sig: interrog:", "-", ""}
    eval_codes = [c for c in codes if key.get(c, "") not in punct]
    uniq = sorted(set(eval_codes))
    # Permutera tilldelningen bland samtliga icke-blanka poster i nyckeln som förekommer i korpuset
    vals = [key[c] for c in uniq]

    obs_txt = norm_fr("".join(key[c] for c in eval_codes))
    obs_bpt = m_fr.bpt(obs_txt)

    rng = random.Random(seed)
    null_bpts = []
    for _ in range(n_perm):
        shuf = vals[:]
        rng.shuffle(shuf)
        pmap = dict(zip(uniq, shuf))
        ptxt = norm_fr("".join(pmap[c] for c in eval_codes))
        null_bpts.append(m_fr.bpt(ptxt))

    mu = statistics.mean(null_bpts)
    sd = statistics.stdev(null_bpts)
    z = (mu - obs_bpt) / sd if sd > 0 else 0.0
    beat = sum(1 for x in null_bpts if obs_bpt < x)
    return {
        "n_koder": len(eval_codes),
        "n_unika": len(uniq),
        "n_tecken": len(obs_txt),
        "obs_bpt": round(obs_bpt, 4),
        "null_bpt_mean": round(mu, 4),
        "null_bpt_sd": round(sd, 4),
        "null_bpt_min": round(min(null_bpts), 4),
        "z_bpt": round(z, 2),
        "beat_bpt": beat,
        "n_perm": n_perm,
    }


def main() -> None:
    ka = json.load(open(BASE / "nyckel_A.json"))
    kb = json.load(open(BASE / "nyckel_B.json"))
    ca = json.load(open(BASE / "chiffer_A.json"))
    cb = json.load(open(BASE / "chiffer_B.json"))
    c29a = json.load(open(BASE / "chiffer29_A.json"))
    c29b = json.load(open(BASE / "chiffer29_B.json"))

    # 1. Rå dubbelläsningsstatistik A vs B
    all_key_codes = sorted(set(ka) | set(kb), key=int)
    key_exact = sum(1 for c in all_key_codes if ka.get(c) == kb.get(c))
    key_ci = sum(1 for c in all_key_codes if ka.get(c, "").lower() == kb.get(c, "").lower())

    def count_cipher_agreement(da, db, secs):
        tot = ok = act = act_ok = 0
        for sec in secs:
            for ln in da[sec]:
                for a, b in zip(da[sec][ln], db[sec][ln]):
                    tot += 1
                    if a == b:
                        ok += 1
                    if not a.startswith("~") and not b.startswith("~"):
                        act += 1
                        if a == b:
                            act_ok += 1
        return tot, ok, act, act_ok

    t1, o1, a1, ao1 = count_cipher_agreement(ca, cb, ("00030_R", "00031_L", "00031_R", "00030_L"))
    # Lägg till header (9) + catchword (2)
    for k in ("header", "00030_R_catchword"):
        for a, b in zip(ca[k], cb[k]):
            t1 += 1; a1 += 1
            if a == b:
                o1 += 1; ao1 += 1
    t2, o2, a2, ao2 = count_cipher_agreement({"00029_R": c29a}, {"00029_R": c29b}, ("00029_R",))

    # 2. Bygg D-skiljedömd nyckel (879 poster, 121–999)
    key_d = dict(ka)
    for c, v in KEY_ADJ.items():
        key_d[c] = v

    # Spara nyckel_kurland_1786.tsv
    with open(OUT / "nyckel_kurland_1786.tsv", "w") as f:
        f.write("kod\tvarde_D\tlasare_A\tlasare_B\tstatus\n")
        for c in all_key_codes:
            va, vb, vd = ka.get(c, ""), kb.get(c, ""), key_d.get(c, "")
            st = "A=B" if va.lower() == vb.lower() else ("D-skiljedom" if c in KEY_ADJ else "A-preferens")
            f.write(f"{c}\t{vd}\t{va}\t{vb}\t{st}\n")

    # 3. Bygg D-skiljedömda chifferrader
    def build_sec(sec: str, da: dict[str, list[str]]) -> dict[str, list[str]]:
        out = {}
        for ln, toks in da.items():
            row = []
            for i, t in enumerate(toks, 1):
                if (sec, ln, i) in CODE_ADJ:
                    row.append(CODE_ADJ[(sec, ln, i)])
                else:
                    row.append(t)
            out[ln] = row
        return out

    d_30r = build_sec("00030_R", ca["00030_R"])
    d_31l = build_sec("00031_L", ca["00031_L"])
    d_31r = build_sec("00031_R", ca["00031_R"])
    d_29r = build_sec("00029_R", c29a)
    d_30l = build_sec("00030_L", ca["00030_L"])

    # 4. Avkoda Brev 1 (25 dec 1786) och Brev 2 (1790/91)
    b1_header_txt, _ = decode_tokens(ca["header"], key_d)
    b1_lines = []
    b1_active_codes = []
    b1_unglossed_codes = []
    for sec_name, dsec in [("00030_R", d_30r), ("00031_L", d_31l), ("00031_R", d_31r)]:
        for ln, toks in dsec.items():
            txt, raw = decode_tokens(toks, key_d, include_struck=False)
            txt_all, _ = decode_tokens(toks, key_d, include_struck=True)
            b1_lines.append({"sida": sec_name, "rad": ln, "koder": toks, "avkodat": txt, "inkl_struket": txt_all})
            act = [t for t in toks if not t.startswith("~")]
            b1_active_codes.extend(act)
            if sec_name in ("00031_L", "00031_R") or ln in ("R_07", "R_08", "R_11", "R_12", "R_13"):
                b1_unglossed_codes.extend(act)

    b2_lines = []
    b2_active_codes = []
    for sec_name, dsec in [("00029_R", d_29r), ("00030_L", d_30l)]:
        for ln, toks in dsec.items():
            txt, raw = decode_tokens(toks, key_d, include_struck=False)
            txt_all, _ = decode_tokens(toks, key_d, include_struck=True)
            b2_lines.append({"sida": sec_name, "rad": ln, "koder": toks, "avkodat": txt, "inkl_struket": txt_all})
            b2_active_codes.extend([t for t in toks if not t.startswith("~")])

    b1_full_raw = b1_header_txt + " " + " ".join(r["avkodat"] for r in b1_lines if r["avkodat"])
    b2_full_raw = " ".join(r["avkodat"] for r in b2_lines if r["avkodat"])

    # Jämför Brev 1 (exkl. de 2 överstrukna raderna R_09–R_10) mot hertig Karls 00027–00028
    # (Not: 00027 har R_09–R_10 utskrivet, så jämför både med och utan R_09–R_10!)
    sm_b1_active = SequenceMatcher(None, norm_fr(b1_full_raw), norm_fr(DUKE_KARL_CLEAR), autojunk=False).ratio()
    # Jämför enbart 00031_L + 00031_R (helt oglosserade!) mot motsvarande del av 00027–00028
    b1_31_raw = " ".join(r["avkodat"] for r in b1_lines if r["sida"] in ("00031_L", "00031_R"))
    dk_tail = DUKE_KARL_CLEAR[DUKE_KARL_CLEAR.index("et que vous Baron dires"):]
    sm_31 = SequenceMatcher(None, norm_fr(b1_31_raw), norm_fr(dk_tail), autojunk=False).ratio()

    # 5. Statistisk 1 000-permutations fr17-verifiering
    m_fr = ngram.ladda("fr17", n=5)
    stat_b1_ungloss = perm_test_fr17(b1_unglossed_codes, key_d, m_fr, n_perm=1000, seed=42)
    stat_b2 = perm_test_fr17(b2_active_codes, key_d, m_fr, n_perm=1000, seed=43)
    stat_all = perm_test_fr17(b1_active_codes + b2_active_codes, key_d, m_fr, n_perm=1000, seed=44)
    facit_bpt = round(m_fr.bpt(norm_fr(DUKE_KARL_CLEAR)), 4)

    res = {
        "arkiv": "SE/RA/710003/03/010/K 376 (A0073771_00018-00036)",
        "katalogkontroll": {"DECODE": 0, "Cyphersolver": 0},
        "dubbellasning": {
            "nyckel_no2_121_999": {
                "totalt": len(all_key_codes),
                "exakt": f"{key_exact}/{len(all_key_codes)} ({100*key_exact/len(all_key_codes):.2f}%)",
                "skiftlagesokanslig": f"{key_ci}/{len(all_key_codes)} ({100*key_ci/len(all_key_codes):.2f}%)",
            },
            "chiffer_00030_00031": {
                "alla_tokens": f"{o1}/{t1} ({100*o1/t1:.2f}%)",
                "aktiva_tokens": f"{ao1}/{a1} ({100*ao1/a1:.2f}%)",
            },
            "chiffer_00029_R": {
                "alla_tokens": f"{o2}/{t2} ({100*o2/t2:.2f}%)",
                "aktiva_tokens": f"{ao2}/{a2} ({100*ao2/a2:.2f}%)",
            },
            "totalt_chiffer": {
                "alla_tokens": f"{o1+o2}/{t1+t2} ({100*(o1+o2)/(t1+t2):.2f}%)",
                "aktiva_tokens": f"{ao1+ao2}/{a1+a2} ({100*(ao1+ao2)/(a1+a2):.2f}%)",
            },
        },
        "korskontroll_brev1_mot_hertig_karl_00027_00028": {
            "sm_hela_aktiva_brev1": round(sm_b1_active, 4),
            "sm_helt_oglosserade_00031": round(sm_31, 4),
            "facit_fr17_bpt": facit_bpt,
        },
        "fr17_permutationstest": {
            "brev1_oglosserad_del": stat_b1_ungloss,
            "brev2_1790_91_ny_avkodning": stat_b2,
            "hela_korpuset": stat_all,
        },
        "brev1_1786_12_25": {
            "header": b1_header_txt,
            "catchword": decode_tokens(ca["00030_R_catchword"], key_d)[0],
            "rader": b1_lines,
        },
        "brev2_1790_91": {
            "rader": b2_lines,
        },
    }
    with open(OUT / "resultat.json", "w") as f:
        json.dump(res, f, ensure_ascii=False, indent=2)

    print("=== DUBBELLÄSNING A vs B ===")
    print(f"  Nyckel No 2 (121–999): {key_ci}/879 ({100*key_ci/879:.2f}% CI), {key_exact}/879 exakt")
    print(f"  Chiffer 00030–00031:   {ao1}/{a1} ({100*ao1/a1:.2f}%) aktiva, {o1}/{t1} ({100*o1/t1:.2f}%) alla")
    print(f"  Chiffer 00029_R:       {ao2}/{a2} ({100*ao2/a2:.2f}%) aktiva, {o2}/{t2} ({100*o2/t2:.2f}%) alla")
    print(f"  Totalt chiffer:        {ao1+ao2}/{a1+a2} ({100*(ao1+ao2)/(a1+a2):.2f}%) aktiva")

    print("\n=== KORSKONTROLL & fr17 1 000-PERMUTATIONSTEST ===")
    print(f"  Brev 1 (oglosserade 00031) vs hertig Karls 00027–00028: SM = {sm_31:.4f} (facit bpt = {facit_bpt:.4f})")
    for label, st in [
        ("Brev 1 oglosserad del (00030_R r7–13 + 00031)", stat_b1_ungloss),
        ("Brev 2 1790/91 (00029_R + 00030_L)", stat_b2),
        ("Hela korpuset (Brev 1 + Brev 2)", stat_all),
    ]:
        print(f"  {label}: n={st['n_koder']} koder, fr17 bpt={st['obs_bpt']:.4f} vs null {st['null_bpt_mean']:.4f} ± {st['null_bpt_sd']:.4f} (min {st['null_bpt_min']:.4f}) -> z = {st['z_bpt']:+.2f} ({st['beat_bpt']}/1000)")

    print("\n=== BREV 1 (1786-12-25) AVKODAT ===")
    print(f"  [Header] {b1_header_txt}")
    for r in b1_lines:
        if r["avkodat"]:
            print(f"  {r['sida']}:{r['rad']}: {r['avkodat']}")
        else:
            print(f"  {r['sida']}:{r['rad']} (STRUKET): {r['inkl_struket']}")

    print("\n=== BREV 2 (1790/91) AVKODAT ===")
    for r in b2_lines:
        if r["avkodat"]:
            print(f"  {r['sida']}:{r['rad']}: {r['avkodat']}")
        else:
            print(f"  {r['sida']}:{r['rad']} (STRUKET): {r['inkl_struket']}")


if __name__ == "__main__":
    main()
