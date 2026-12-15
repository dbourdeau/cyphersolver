#!/usr/bin/env python3
"""Dimensions automatiques A1-A8 de la grille v1 + descripteurs de contrôle, pour les 207 unités.
usage : python3 -I auto.py <src> <units_207.json> > auto.tsv
"""
import json, os, re, sys
from collections import Counter

src, units_path = sys.argv[1:3]
chains = {x['chain_id']: x for x in json.load(open(os.path.join(src, 'chains_all.json'), encoding='utf-8'))}
PARTS = {'20r.8+47r.1': ['20r.8', '47r.1'], '46v.11+13r.1': ['46v.11', '13r.1']}
AR = re.compile(r'[ء-ي]')
SKEL = [set('بتثني'), set('جحخ'), set('دذ'), set('رز'), set('سش'), set('صض'), set('طظ'), set('عغ'), set('فق'), set('هة')]


def same_skel(ls):
    return any(set(ls) <= s for s in SKEL)


def style_of(cid):
    s = chains[cid].get('style') or ''
    m = re.search(r'(?:as|of) (?:chain )?(\d+[rv]\.\d+)', s)
    if m and m.group(1) in chains:
        s += ' || ' + (chains[m.group(1)].get('style') or '')
    return s


def num(x):
    try:
        return int(str(x).split()[0])
    except Exception:
        return None


cols = ['unite', 'A1_longueur', 'A1_classe', 'A2_formes', 'A3_homoph_n', 'A3_homoph_lettres', 'A4_polyv_n',
        'A4_polyv_meme_squelette', 'A5_glose', 'A6_famille', 'A7_separateurs', 'A8_derivees', 'A8_avec_lettre',
        'C_excedent', 'C_reponse', 'C_coherence']
print('\t'.join(cols))
for u in json.load(open(units_path)):
    ids = PARTS.get(u, [u])
    k = json.load(open(os.path.join(src, 'ke', u + '.json'), encoding='utf-8'))
    m = k.get('measures') if isinstance(k.get('measures'), dict) else {}
    signs = num(k.get('signs')) or num(chains[ids[0]].get('signs_total'))
    letters = num(k.get('letters'))
    cls = '' if signs is None else ('<40' if signs < 40 else '40-79' if signs < 80 else '80-119' if signs < 120 else '>=120')
    key = k.get('key') if isinstance(k.get('key'), dict) else {}
    key = {s: v for s, v in key.items() if isinstance(v, dict)}
    shapes = m.get('shapes') if isinstance(m.get('shapes'), int) else (len(k['shapes']) if isinstance(k.get('shapes'), list) else (len(key) or ''))
    # A3 homophones
    h = m.get('letters_with_two_or_more_shapes')
    if not isinstance(h, dict):
        inv = {}
        for s, v in key.items():
            for l in v:
                inv.setdefault(l, set()).add(s)
        h = {l: sorted(ss) for l, ss in inv.items() if len(ss) >= 2}
    # A4 polyvalence
    poly = [list(v) for v in key.values() if len(v) >= 2]
    poly_skel = sum(same_skel(p) for p in poly)
    # A6 famille, A7 séparateurs
    st = ' '.join(style_of(c) for c in ids).lower()
    if re.search(r'tree script|tashifi|ordinary arabic letters', st):
        fam = 'S'
    else:
        L = bool(re.search(r'letter|pseudo-arabic|hebrew', st)); N = bool(re.search(r'numeral|digit', st))
        fam = 'LN' if L and N else 'L' if L else 'N' if N else 'G'
    if re.search(r'dotted[- ]alif|dotted stem|dotted divider|dotted-stem', st):
        sep = 'POINTE'
    elif re.search(r'divider|separator', st):
        sep = 'AUTRE'
    else:
        sep = 'ND'
    # A8 auto-dérivation
    der = withl = 0
    for sh in k.get('shapes') or []:
        if not isinstance(sh, dict):
            continue
        ls = set(AR.findall(sh.get('description') or ''))
        if not ls or sh.get('label') not in key:
            continue
        withl += 1
        maj = Counter(key[sh['label']]).most_common(1)[0][0]
        if maj in ls:
            der += 1
    red = any(bool(chains[c].get('red_gloss')) for c in ids)
    exc = '' if signs is None or letters is None else signs - letters
    ans = chains[ids[0]].get('answered')
    coh = m.get('consistency_letter', '')
    print('\t'.join(str(x) for x in [u, signs, cls, shapes, len(h), ' '.join(sorted(h)), len(poly), poly_skel, red, fam, sep,
                                     der, withl, exc, ans, coh]))
