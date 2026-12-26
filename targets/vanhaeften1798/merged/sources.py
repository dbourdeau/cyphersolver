#!/usr/bin/env python3
"""Loads every published table of the Vienna code (1796-1809, Dutch and French) and every letter set beside its clear copy.
Run alone, it writes disagreements.tsv: the codes for which the sources differ, before any decision. Needs numpy (through hae.py)."""
import sys, os, re, csv
W = os.path.dirname(os.path.abspath(__file__)) + '/'
V = W + '../'
P98 = V + 'validation/src/pairs-2312/'
OLD = V + 'validation/src/'
sys.path[:0] = [P98, V + 'spaen1804/full', V + 'spaen1804/complete']
import hae
import test_new_pages as N4
norm = hae.norm
key = lambda c: (int(re.match(r'\d+', c)[0]), c)
MARK = {'v': '', '+': '-', 'o': '"', '#': '+', ':': '°', '~': '°'}     # Team CIARA's marks -> ours (PR #4013)

# ---- tables -------------------------------------------------------------------------------------------------
def rows(p):
    return [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip() and l[0] != '#']
def table(p):
    """{code: (value as written, status)}; rows without a value are left out, except nulls"""
    T = {}
    for r in rows(p):
        if r[0] == 'code' or len(r) < 3: continue
        s = r[2].strip()
        if norm(r[1]) or s == 'null': T[r[0]] = (r[1], s)
    return T
MISREAD = set('137- 270° 381° 438 475 478- 613° 631- 647" 657+ 733" 758" 880° 892-'.split())   # spaen1804/full/NOTES.md
def ciara():
    """key-stage1.tsv; class X = sure, S and X- = probable. Two places misread for their mark are dropped (PR #4303):
    22+ (scan: 22o) and 640: (scan: 640v); 88: (scan: 88o) goes under 88 with a ring."""
    T = {}
    for r in rows(V + 'vienna1808/key-stage1.tsv'):
        if len(r) < 3 or r[0] in ('22+', '640:'): continue
        c = '88o' if r[0] == '88:' else r[0]
        if c[-1] in MARK and norm(r[1]): T[c[:-1] + MARK[c[-1]]] = (r[1].strip('-'), 'sure' if r[2] == 'X' else 'probable')
    return T
F07 = V + "../spaen1807/vienna_contribution/"; F06 = V + "../spaen1807/v549-1806/n46/"
def fcode(c):
    m = re.match(r"(\d+)([v+o#:])$", c); return m[1] + MARK[m[2]] if m else "?"
def french_tables():
    a = {fcode(r[0]): (r[1].split("|")[1], "sure") for r in rows_f(F07 + "march/key.tsv") if r[0] != "code"}
    b = {fcode(r[0]): (r[1], "sure") for r in rows_f(F06 + "table-all.tsv") if r[0] != "code" and r[4] == "sure" and r[1]}
    a.pop("?", 0); b.pop("?", 0); return a, b
def rows_f(p): return [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8") if l.strip() and not l.startswith("# ")]
def sources():
    c1 = {c: x for c, x in table(V + 'spaen1804/values_1804.tsv').items() if c not in MISREAD}
    f7, f6 = french_tables()
    return {'v4': table(V + 'key.tsv'), 'v5': table(P98 + 'TABLE-v5.tsv'), '1804a': c1,
            '1804b': table(V + 'spaen1804/full/values_1804_full.tsv'),
            '1804c': table(V + 'spaen1804/complete/values_1804_complete.tsv'), '1808': ciara(), '1807': f7, '1806': f6}

# ---- letters with their clear copies: {name: (codes, clear letters, word starts)} ----------------------------
def letters98():
    a, t = OLD, V + 'transcription_v'
    PC = {n: ([f'{a}chiffre/CHIFFRE-{n}.txt'], [f'{a}clairs/CLAIR-{n}.txt']) for n in ('N29', 'N30', 'N32', 'N33')}
    PC['N34'] = ([a + 'chiffre-ecart/CHIFFRE-N34.txt'], [a + 'clairs/ECART/CLAIR-N34.txt'])
    q = P98
    PC['N22'] = ([q + 'copie-c1/v0018R.txt', q + 'copie-c1/v0019L.txt', t + '0021.txt'], [q + 'clair-a/N22.txt'])
    PC['N23'] = ([a + 'chiffre-n23/CHIFFRE-N23.txt', t + '0041.txt', t + '0042.txt', t + '0039.txt'], [a + 'clairs-n23/CLAIR-N23.txt'])
    PC['N26'] = ([a + 'chiffre-n26/CHIFFRE-N26.txt', q + 'copie-c3/v0085L.txt', q + 'copie-c3/v0089R.txt', q + 'copie-c2/v0090L.txt', a + 'chiffre-n27/CHIFFRE-N27-v2.txt'], [a + 'clairs-n26/CLAIR-N26-complet.txt'])
    PC['N27'] = ([q + 'copie-c2/v0090R.txt', q + 'copie-c2/v0091L.txt', t + '0093.txt'], [a + 'clairs-n27/CLAIR-N27-complet.txt'])
    PC['N31'] = ([a + 'chiffre/CHIFFRE-N31.txt', t + '0310.txt', t + '0311.txt'], [a + 'clairs/CLAIR-N31.txt'])
    PC['NOV12'] = ([q + 'copie-c1/v0482R.txt', q + 'copie-c1/v0483L.txt', t + '0484.txt'], [q + 'clair-a/NOV14.txt'])
    PC['NOV23'] = ([t + '0497.txt', q + 'copie-c1/v0498L.txt'], [q + 'clair-a/NOV24.txt'])
    PC['N228'] = ([t + '0277.txt', t + '0278.txt'], [q + 'clair-h1/H.txt'])
    return {'98:' + n: (hae.groups(g), *hae.clear(c)) for n, (g, c) in PC.items()}
def letters04():
    return {'04:' + d: ([g for _, g in G], C, B) for d, (G, C, B) in N4.full().items()}
FIX = {('13', 'L07', 9): '22o', ('55', 'L09', 4): '88o', ('55', 'L08', 14): '83+', ('62', 'L04', 14): '640v', ('62', 'L04', 15): '392v'}   # scans looked at again: ../NOTES.md and PR #4303
def letters08(names):
    R = {}
    for n in names:
        G = []
        for l in open(V + f'vienna1808/no{n}-cipher.txt', encoding='utf-8'):
            t = l.split()
            if not l.startswith('L'): continue
            for i, g in enumerate(t[1:], 1):
                g = FIX.get((n, t[0], i), g)
                G.append(g[:-1] + MARK[g[-1]] if g[-1] in MARK else g)      # '?' and '.' stay: no value
        txt = [re.sub(r'^D\d+ ', '', l.rstrip('\n')) for l in open(V + f'vienna1808/no{n}-decipher.txt', encoding='utf-8') if l[0] != '#' and l.strip()]
        C = ''; B = set()
        for w in re.split(r"[\s.,;:!?()'’—–-]+", ' '.join(re.sub(r'\[.*?\]', ' ', x) for x in txt)):
            if norm(w): B.add(len(C)); C += norm(w)
        B.add(len(C)); R['08:' + n] = (G, C, B)
    return R
def words(t):
    C = ""; B = set()
    for w in re.split(r"[\s.,;:!?()\[\]'’/—–=-]+", re.sub(r"[-=]\n", "", t)):
        if norm(w): B.add(len(C)); C += norm(w)
    B.add(len(C)); return C, B
def text(p): return words("".join(l for l in open(p, encoding="utf-8") if l[0] != "#"))
def frenchletters(names):
    P = {"23": ("march/groups23.tsv", 4, "march/train23.txt"), "7": ("january/vienna_groups.tsv", 9, "january/vienna_clear_copy.txt"),
         "21": ("march14/groups21.tsv", 4, "references/heldout21.txt"), "26": ("march/groups26.tsv", 4, "references/reference26.txt")}
    R = {}
    for n in names:
        if n == "46": R["06:46"] = ([fcode(g) for l in open(F06 + "cipher.txt", encoding="utf-8") if l[0] != "#" for g in l.split()[1:]], *text(F06 + "clear.txt")); continue
        g, i, t = P[n]; R["07:" + n] = ([fcode(r[i]) if len(r) > i else "?" for r in rows_f(F07 + g)[1:]], *text(F07 + t))
    return R
def training(): return {**letters98(), **letters04(), **letters08(("13", "55", "62")), **frenchletters(("46", "23", "7"))}
def held(): return {**letters08(("27", "48")), **frenchletters(("21", "26"))}

# ---- comparison of the sources -------------------------------------------------------------------------------
def compare():
    """for each code: {normalised value: [(source, value, status)]}"""
    S = sources(); R = {}
    for s, T in S.items():
        for c, (v, st) in T.items(): R.setdefault(c, {}).setdefault('' if st == 'null' else norm(v), []).append((s, v, st))
    return R
def kind(vals):
    """cut = every pair of values differs by one letter or one contains the other; else conflict"""
    v = sorted(vals)
    return 'cut' if all(a and b and (hae.lev(a, b) <= 1 or a in b or b in a) for i, a in enumerate(v) for b in v[i + 1:]) else 'conflict'
if __name__ == '__main__':
    for s, T in sources().items(): print(s, 'values', len(T), 'sure', sum(x[1] == 'sure' for x in T.values()))
    R = compare(); D = {c: x for c, x in R.items() if len(x) > 1}
    from collections import Counter
    print('codes', len(R), '| in two sources or more', sum(len({s for l in x.values() for s, _, _ in l}) > 1 for x in R.values()), '| differ', len(D), Counter(kind(x) for x in D.values()))
    for n, L in (('training', training()), ('held out', held())):
        for d, (G, C, B) in L.items(): print(n, d, 'groups', len(G), 'clear letters', len(C), 'words', len(B) - 1)
    with open(W + 'disagreements.tsv', 'w', encoding='utf-8') as f:
        print('code\tkind\tvalues (source: value, status)', file=f)
        for c in sorted(D, key=key): print(c, kind(D[c]), ' | '.join(f'{s}: {v or "null"}, {st}' for l in D[c].values() for s, v, st in l), sep='\t', file=f)
