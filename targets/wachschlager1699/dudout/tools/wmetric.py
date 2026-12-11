#!/usr/bin/env python3
"""Wachschlager 1699 - metrique de couverture lexicale (sans glose).

S = lettres couvertes par des mots du lexique (segmentation DP maximisant la couverture,
mots de longueur >= 2) / lettres totales. Groupe absent de la table : 2 lettres non couvertes.
Normalisation 'early' : minuscules, accents et umlauts retires, ss pour ß, j->i, v->u, a-z seulement.
Temoins : 200 cles = permutation aleatoire des valeurs de la table a l interieur de chaque classe de longueur (1, 2, >=3 lettres), graine fixe.
"""
import json, random, re, sys, unicodedata

PENALTY = 2


def norm(s):
    s = s.replace('ß', 'ss').replace('ſ', 's')
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch)).lower()
    s = s.replace('j', 'i').replace('v', 'u')
    return re.sub(r'[^a-z]', '', s)


def load_table(path):
    t = json.load(open(path, encoding='utf-8'))
    return {k: norm(v) for k, v in t.items() if not k.startswith('_')}


def load_lex(path):
    return set(w for w in (l.strip() for l in open(path, encoding='utf-8')) if len(w) >= 2)


def parse_groups(text):
    out = []
    for g in re.split(r'[.\s]+', text.strip()):
        g = re.sub(r'\[.*?\]', '', g).replace('?', '')
        if g.isdigit():
            out.append(g)
    return out


def coverage(segments, lex, maxlen):
    """segments: list of strings (letters) or None (unknown group)."""
    tot = cov = 0
    for seg in segments:
        if seg is None:
            tot += PENALTY
            continue
    # concatenate known runs between unknowns
    runs, cur = [], ''
    for seg in segments:
        if seg is None:
            runs.append(cur); cur = ''
        else:
            cur += seg
    runs.append(cur)
    for r in runs:
        n = len(r)
        tot += n
        best = [0] * (n + 1)
        for i in range(1, n + 1):
            b = best[i - 1]
            for L in range(2, min(maxlen, i) + 1):
                if r[i - L:i] in lex:
                    v = best[i - L] + L
                    if v > b:
                        b = v
            best[i] = b
        cov += best[n]
    return cov / tot if tot else 0.0


def decode(groups, table):
    return [table.get(g) if table.get(g) else None for g in groups]


def controls(groups, table, lex, n=200, seed=20261201):
    rng = random.Random(seed)
    # permutation a l'interieur de chaque classe de longueur de valeur (1 lettre, 2 lettres, >= 3 lettres)
    classes = {}
    for c in sorted(table, key=int):
        classes.setdefault(min(len(table[c]), 3), []).append(c)
    maxlen = max(len(w) for w in lex)
    res = []
    for _ in range(n):
        t2 = {}
        for k in sorted(classes):
            cs = classes[k]
            v = [table[c] for c in cs]
            rng.shuffle(v)
            t2.update(zip(cs, v))
        res.append(coverage(decode(groups, t2), lex, maxlen))
    return res


def measure(groups, table, lex, n=200, seed=20261201):
    maxlen = max(len(w) for w in lex)
    s = coverage(decode(groups, table), lex, maxlen)
    c = controls(groups, table, lex, n, seed)
    return s, c


if __name__ == '__main__':
    table = load_table(sys.argv[1]); lex = load_lex(sys.argv[2])
    groups = parse_groups(open(sys.argv[3], encoding='utf-8').read())
    s, c = measure(groups, table, lex)
    print('groups', len(groups), 'S', round(s, 4), 'ctrl max', round(max(c), 4),
          'mean', round(sum(c) / len(c), 4))
