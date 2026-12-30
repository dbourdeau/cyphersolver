#!/usr/bin/env python3
"""Compare our transcription and decryption of DCXXI.7.652.2 with George Lasry's groups (his file of 30 Dec 2026,
research/ww1ciphers_lasry_2026-12-30b/records.json, message 15934). Writes comparison.tsv, one row per unit of his.

His units are often runs of several signs (e.g. 24ñyO17=tsirn), ours single signs, so the two are aligned on the typed
characters: both are upper-cased, and O/o -> 0 and I -> 1 (the glyphs are the same on this machine). Each of his units
is matched with our signs that cover the same characters. Verdicts: agree; transcription differs (the characters
differ); key differs (same characters, other values); ours only / his only (one side leaves it unread, ·)."""
import json, pathlib, difflib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import decode as D

RECHECK = {
    'Ñ': 'unresolved: no tilde on the N at 5x (N = t); his Ñ = s gives después (slip)',
    '2o': 'unresolved: 2 then a small o at the line end; neither 20 (p) nor 2, O (e, r) gives the o of llevado',
    '24mo6': 'ours: M, O, 6 = u, r, a gives jefatura (slip jefatura); his o6 = c',
    'l6': 'ours: 16 = m, Belem (slip Belem)',
    'O': 'ours: 0 the figure (g) in consignado; his letter O = r',
    '2o4': 'ours: at 2x the small o sits above the line between 2 and 4 (a stray mark); 4 = c gives cateada, the slip has cateada',
    'o72o8': 'ours: at 3.5x the last figure is a 9 typed over an 8 (09 = f, defensor; slip defensor)',
    'lo8': 'unresolved: a figure 1 with a dot (stray) before o8 in "de la"; neither reading gives a letter that belongs',
    'O4': 'ours: in red ink 04-L/ and 4 04-15 read Av. and Cal. with 04 = a; letter O + 4 gives rc',
    '24ñyO17': 'ours: 0 here read as the figure 0 = g (consignando, slip consignándome); his O = r',
    'nru622l7rna': 'ours: nru622 17rna, tomar nota (slip "tomar nota"); a dot between 22 and 17',
    '16ytm226': 'same characters; ours 16 Y | T M 2 26 04 (mi nueva), his minura + a',
}

BYUNIT = {
    23: 'ours has one sign more after this 6: a faint inverted V (X with its lower half missing?) = j, the j of jefatura (slip); his groups have no unit for it',
    136: 'both unread: e 1 E o2 for "el 28" (slip); no key here gives 8',
    186: 'ours: the fourth sign is a J with a V typed under it; read V (l), Hollywood',
}


def typed(u):
    u = u.rstrip('?')
    return u.upper()


def norm(s):
    return s.upper().replace('O', '0').replace('I', '1').replace('(?)', '')


def main():
    L = D.layers()
    ours = []                                   # (normalised chars of one unit, value, word id)
    for item, wid, units, t, ctx in D.load_words():
        for u in units:
            v = D.value(u, L)
            ours.append((norm(typed(u)), v[0], wid))
    recs = json.loads((ROOT / 'research/ww1ciphers_lasry_2026-12-30b/records.json').read_text(encoding='utf-8'))
    g = next(r for r in recs if r['mid'] == '15934')['fields']['Groups (unit=value, · = not read)']
    his = [tuple(tok.rsplit('=', 1)) for tok in g.split()]
    # character streams with owner indices
    oc, oi = [], []
    for k, (s, v, w) in enumerate(ours):
        for ch in s: oc.append(ch); oi.append(k)
    hc, hi = [], []
    for k, (s, v) in enumerate(his):
        for ch in norm(s): hc.append(ch); hi.append(k)
    sm = difflib.SequenceMatcher(None, oc, hc, autojunk=False)
    cover = {k: set() for k in range(len(his))}
    same = {k: True for k in range(len(his))}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        for j in range(j1, j2):
            if op == 'equal': cover[hi[j]].add(oi[i1 + (j - j1)])
            else:
                same[hi[j]] = False
                if i2 > i1: cover[hi[j]].add(oi[min(i2 - 1, i1 + (j - j1))])
        if op in ('delete', 'replace') and j2 == j1 and j1 > 0:
            same[hi[j1 - 1]] = False
    rows = ['letter\tunit\tour group\this group\tour value\this value\tverdict\tword id\trecheck']
    cnt = {}
    for k, (hs, hv) in enumerate(his):
        idx = sorted(cover[k])
        og = ' '.join(ours[i][0] for i in idx)
        ov = ''.join(ours[i][1] for i in idx)
        wid = ','.join(sorted({ours[i][2] for i in idx}))
        if not same[k] or norm(hs) != ''.join(ours[i][0] for i in idx): ver = 'transcription differs'
        elif ov == hv: ver = 'agree'
        elif '·' in hv and '·' not in ov: ver = 'ours only'
        elif '·' in ov and '·' not in hv: ver = 'his only'
        else: ver = 'key differs'
        cnt[ver] = cnt.get(ver, 0) + 1
        rows.append(f'DCXXI.7.652.2\t{k + 1}\t{og}\t{hs}\t{ov}\t{hv}\t{ver}\t{wid}\t{(BYUNIT.get(k + 1) or RECHECK.get(hs, '')) if ver != 'agree' else ''}')
    (HERE / 'comparison.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(len(his), cnt)


if __name__ == '__main__':
    main()
