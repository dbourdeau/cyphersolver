#!/usr/bin/env python3
"""mesure_v2.py - lewenhaupt1707, protocole v2 (17/12/2026).

Mesure UNIQUE sur la page entiere R0000913_00191 (duplicata glose, portion vierge).
Comparaison sur le texte mis bout a bout : dechiffrement (cle gelee) de TOUTES les
lignes de chiffres de la page, dans l'ordre, contre TOUTE la glose de la page, dans
l'ordre. Alignement global de sequences de caracteres = distance de Levenshtein
(Needleman-Wunsch a couts unitaires : substitution 1, insertion 1, suppression 1,
egalite 0 ; aucun parametre libre).
  A = 1 - lev(D, G) / max(|D|, |G|)   (apres normalisation, identique a la v1)

Trois lecteurs aveugles : A_obs = mediane des trois A ; pour chaque temoin k,
C_k = mediane des trois A obtenus avec la cle temoin k.
Critere : 0/200 temoins >= A_obs ET A_obs >= max(C_k) + 0,30 ET A_obs >= 0,60.

Usage : python3 -I mesure_v2.py KEY.tsv OUT.json LECTEUR1.txt LECTEUR2.txt LECTEUR3.txt
Format lecteur : '# commentaire', 'C<TAB>codes' (? = illisible), 'G<TAB>glose'
(ILLEG = passage illisible), 'T<TAB>clair dans la ligne de chiffres' (ignore).
"""
import hashlib
import json
import random
import statistics
import sys
import unicodedata

KEY_SHA256 = "2e8501a9e0fff0acb6497ff5c5a5f504a287cad2d158a37efd7769ec25687aaf"
SEED = 20261217
N_CONTROLS = 200
CRIT_ABS = 0.60
CRIT_MARGIN = 0.30
MIN_CHARS = 200


def load_key(path):
    raw = open(path, "rb").read()
    h = hashlib.sha256(raw).hexdigest()
    if h != KEY_SHA256:
        sys.exit(f"CLE NON CONFORME AU GEL : {h}")
    key = {}
    for line in raw.decode("utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        code, val = line.split("\t", 1)
        key[code.strip()] = val.strip()
    return key


def norm(s):
    s = s.lower()
    for a, b in (("ä", "a"), ("ö", "o"), ("ü", "u"), ("å", "a"), ("ß", "ss"),
                 ("v", "u"), ("j", "i"), ("y", "i")):
        s = s.replace(a, b)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if "a" <= c <= "z")
    while "ii" in s:
        s = s.replace("ii", "i")
    return s


def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def read_reader(path):
    codes, gloss = [], []
    for raw in open(path, encoding="utf-8"):
        raw = raw.rstrip("\n")
        if raw.startswith("C\t"):
            codes += [c.strip(".").strip() for c in raw[2:].split() if c.strip(".").strip()]
        elif raw.startswith("G\t"):
            gloss.append(raw[2:].replace("ILLEG", " "))
    return codes, norm(" ".join(gloss))


def score(key, codes, g):
    d = norm("".join(key.get(c, "") for c in codes))  # code absent ou '?' = vide
    m = max(len(d), len(g))
    return (1 - lev(d, g) / m if m else 0.0), len(d)


def main():
    key = load_key(sys.argv[1])
    readers = [read_reader(p) for p in sys.argv[3:]]
    if len(readers) != 3:
        sys.exit("il faut exactement trois lecteurs")
    real = [score(key, c, g) for c, g in readers]
    a_each = [r[0] for r in real]
    a_obs = statistics.median(a_each)
    d_len = statistics.median(r[1] for r in real)
    g_len = statistics.median(len(g) for _, g in readers)
    codes = sorted(key)
    vals = [key[c] for c in codes]
    rng = random.Random(SEED)
    ctrl = []
    for _ in range(N_CONTROLS):
        v = vals[:]
        rng.shuffle(v)
        k2 = dict(zip(codes, v))
        ctrl.append(statistics.median(score(k2, c, g)[0] for c, g in readers))
    best = max(ctrl)
    ge = sum(1 for c in ctrl if c >= a_obs)
    measurable = d_len >= MIN_CHARS and g_len >= MIN_CHARS
    passed = measurable and ge == 0 and a_obs >= best + CRIT_MARGIN and a_obs >= CRIT_ABS
    out = {
        "A_per_reader": [round(x, 4) for x in a_each],
        "A_obs_median": round(a_obs, 4),
        "codes_per_reader": [len(c) for c, _ in readers],
        "median_len_decryption": d_len, "median_len_gloss": g_len,
        "controls": N_CONTROLS, "seed": SEED,
        "best_control": round(best, 4), "mean_control": round(sum(ctrl) / len(ctrl), 4),
        "controls_ge_obs": ge,
        "criterion": f"0/200 controls >= A_obs AND A_obs >= best+{CRIT_MARGIN} AND A_obs >= {CRIT_ABS}",
        "measurable": measurable,
        "verdict": "PASS" if passed else ("FAIL" if measurable else "NOT MEASURABLE (= not passed)"),
    }
    json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
