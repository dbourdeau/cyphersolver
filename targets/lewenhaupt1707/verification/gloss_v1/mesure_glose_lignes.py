#!/usr/bin/env python3
"""mesure_glose_lignes.py - lewenhaupt1707, amendement 1 (17/12/2026).

La glose du duplicata est une ligne de texte courant ecrite AU-DESSUS de chaque
ligne de chiffres (pas une glose par groupe). Unite de mesure = la ligne.

Usage : python3 -I mesure_glose_lignes.py KEY.tsv T183.txt T185.txt OUT.json BLIND1.txt [BLIND2.txt ...]
Format du lecteur aveugle (fichiers dans l'ordre du manuscrit) :
  # commentaire (image/page/ligne)
  C<TAB>codes separes par des espaces (? = illisible)
  G<TAB>glose de la ligne au-dessus de ces chiffres (ILLEG dans le texte = ligne exclue ; vide = pas de glose)
  T<TAB>texte en clair ecrit dans la ligne de chiffres (ignore pour la mesure)
Chaque C est apparie au G qui le precede immediatement (ou le suit si le lecteur l'a mis apres : on prend le G le plus proche precedent).
Portion M : entre la meilleure fenetre des 10 derniers groupes de T183 et la meilleure fenetre des 10 premiers de T185 (>= 6/10 chacun).
"""
import json
import random
import sys
import unicodedata

SEED = 20261217
N_CONTROLS = 200
CRIT_ABS = 0.85
CRIT_MARGIN = 0.30


def load_key(path):
    key = {}
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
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


def read_blind(paths):
    lines = []  # (codes, gloss)
    for p in paths:
        last_g = None
        for raw in open(p, encoding="utf-8"):
            raw = raw.rstrip("\n")
            if raw.startswith("G\t") or raw == "G":
                last_g = raw[2:] if len(raw) > 1 else ""
            elif raw.startswith("C\t"):
                codes = [c.strip(".").strip() for c in raw[2:].split()]
                codes = [c for c in codes if c]
                lines.append((codes, last_g))
                last_g = None
    return lines


def t_codes(path, head=None, tail=None):
    toks = [t for t in open(path, encoding="utf-8").read().split() if t not in ("|",)]
    if head:
        return [t for t in toks if t != "?"][:head]
    return toks[-tail:]


def best_window(flat, pat):
    best = (-1, -1)
    for i in range(len(flat) - len(pat) + 1):
        s = sum(1 for a, b in zip(flat[i:i + len(pat)], pat) if a == b)
        if s > best[0]:
            best = (s, i)
    return best


def score(key, lines):
    dist = tot = n = 0
    for codes, gl in lines:
        d = norm("".join(key.get(c, "") for c in codes))
        g = norm(gl)
        m = max(len(d), len(g))
        if m == 0:
            continue
        dist += lev(d, g)
        tot += m
        n += 1
    return (1 - dist / tot if tot else 0.0), n


def main():
    key = load_key(sys.argv[1])
    lines = read_blind(sys.argv[5:])
    flat, owner = [], []
    for li, (codes, _) in enumerate(lines):
        for c in codes:
            flat.append(c)
            owner.append(li)
    s1, i1 = best_window(flat, t_codes(sys.argv[2], tail=10))
    s2, i2 = best_window(flat, t_codes(sys.argv[3], head=10))
    start_g, end_g = i1 + 10, i2  # group indices [start_g, end_g)
    deviation = []
    if s1 < 6 or s2 < 6 or end_g <= start_g:
        deviation.append(f"window match too weak or inverted (s183={s1}, s185={s2})")
    # lines wholly or mostly inside M (line kept if majority of its groups lie in M)
    m_lines, excluded = [], 0
    for li, (codes, gl) in enumerate(lines):
        idx = [k for k, o in enumerate(owner) if o == li]
        if not idx:
            continue
        inside = sum(1 for k in idx if start_g <= k < end_g)
        if inside * 2 <= len(idx):
            continue
        if gl is None or "ILLEG" in gl:
            excluded += 1
            continue
        m_lines.append((codes, gl))
    groups_in_m = sum(len(c) for c, _ in m_lines)
    if groups_in_m < 100:
        deviation.append(f"M has {groups_in_m} groups < 100")
    real, n = score(key, m_lines)
    codes = sorted(key)
    vals = [key[c] for c in codes]
    rng = random.Random(SEED)
    ctrl = []
    for _ in range(N_CONTROLS):
        v = vals[:]
        rng.shuffle(v)
        ctrl.append(score(dict(zip(codes, v)), m_lines)[0])
    best = max(ctrl)
    passed = real >= CRIT_ABS and real >= best + CRIT_MARGIN and not deviation
    out = {
        "window_183": [s1, i1], "window_185": [s2, i2],
        "M_group_range": [start_g, end_g], "lines_scored": n, "lines_excluded": excluded,
        "groups_in_scored_lines": groups_in_m,
        "char_agreement": round(real, 4), "controls": N_CONTROLS, "seed": SEED,
        "best_control": round(best, 4), "mean_control": round(sum(ctrl) / len(ctrl), 4),
        "controls_ge_real": sum(1 for c in ctrl if c >= real),
        "criterion": f">= {CRIT_ABS} and >= best_control + {CRIT_MARGIN}",
        "deviations": deviation,
        "verdict": "PASS" if passed else ("FAIL" if not deviation else "NOT VALID (fallback needed)"),
    }
    json.dump(out, open(sys.argv[4], "w", encoding="utf-8"), indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
