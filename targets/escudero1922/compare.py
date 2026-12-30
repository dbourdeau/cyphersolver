#!/usr/bin/env python3
"""Compare our transcription and decryption unit by unit with George Lasry's groups (his file of 30 Dec 2026,
research/ww1ciphers_lasry_2026-12-30b/records.json). Writes comparison.tsv.

A unit is his unit: each figure is one unit, each run of letters (e.g. UWFTSKWE) is one unit, read by our
reversed-letter alphabet as a whole and given · by him.
Units are normalised (typed I and O in figures read as 1 and 0; figures >= 10 compared as integers).
"""
import json, pathlib, difflib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import decode as D

# verdicts after re-checking each disagreement on the scan at 3-6x (PIL crops)
RECHECK = {
    '672.04': 'ours: F and K clear at 4x (FSKTOUOIK; pencil gloss rendición)',
    '672.07': 'ours: tilde on N and final E clear at 4x (ÑSRSE; gloss Jefes)',
    '672.09': 'unresolved: N/Ñ and F/E under the pencil gloss; our reading gives the glossed ejército',
    '672.11': 'ours: Q with tail and C at 6x (WKDOQCI; gloss antiguo)',
    '672.13': 'unresolved: the figure after the second S is crossed by pencil; 32 gives ejército, 62 is outside the key',
    '672.15': 'his: C at 4x (UWEDCMI = castulo); our first reading O corrected',
    '672.16': 'ours: PSFKWKTS7 at 4x (W partly faint); gloss Hernández',
    '672.17': 'ours: F and E at 4x (WFOEDSI)',
}
LETTERS = {'DCXXI.6.624.2': '15922', 'DCXXI.7.672.1': '15942', 'DCXXI.7.682.1': '15947'}


def norm(u):
    u = u.rstrip('?').replace('(?)', '')
    if is_fig(u):
        u = u.replace('I', '1').replace('O', '0')
        return str(int(u)) if int(u) >= 10 else u
    return u


def split_mixed(s):
    out, i = [], 0
    while i < len(s):
        a, b = s[i], s[i + 1:i + 2]
        c = s[i + 2:i + 3]
        if a.isdigit() and b and (b.isdigit() or b in 'IO'):
            out.append(a + b); i += 2
        elif a in 'IO' and b.isdigit() and not c.isdigit():
            out.append(a + b); i += 2
        else:
            out.append(a); i += 1
    return out


def is_fig(t):
    if t in ('7', '8', '9'): return False          # 9, 8, 7 = x, y, z of the reversed-letter alphabet
    return len(t) == 2 and set(t) <= set('0123456789IO')


def group_runs(units):
    out = []
    for t in units:
        t = t.rstrip('?')
        if t == '|': out.append(''); continue      # line break inside a word: his file splits the group there
        if not is_fig(t) and out and out[-1] and not is_fig(out[-1]) and out and not is_fig(out[-1]):
            out[-1] += t
        else:
            out.append(t)
    return [t for t in out if t]


def his_units(mid):
    recs = json.loads((ROOT / 'research/ww1ciphers_lasry_2026-12-30b/records.json').read_text(encoding='utf-8'))
    g = next(r for r in recs if r['mid'] == mid)['fields']['Groups (unit=value, · = not read)']
    out = []
    for tok in g.split():
        u, v = tok.rsplit('=', 1)
        u = u.replace('(?)', '')
        if any(c.isdigit() for c in u) and any(c.isalpha() and c not in 'IO' for c in u):
            for t in group_runs(split_mixed(u)): out.append((norm(t), v, u))
        elif any(c.isdigit() for c in u) or (len(u) == 2 and set(u) <= set('IO')):
            out.append((norm(u), v, u))
        else:
            out.append((u, v, u))
    return out


def val(g, key, ext):
    if is_fig(g):
        if g in key: return key[g]
        return (ext[g] + '*') if g in ext else '·'
    return ''.join(key.get(c, '·') for c in g)


def main():
    key = D.load_key()
    ext = D.load_ext() if hasattr(D, 'load_ext') else {}
    rows = ['letter\tunit\tour group\this group\tour value\this value\tverdict\tword id\trecheck']
    summary = {}
    words = D.load_words()
    for item, mid in LETTERS.items():
        ours = [(norm(u), wid) for (it, wid, units, _, _) in words if it == item for u in group_runs(units)]
        his = his_units(mid)
        a, b = [o[0] for o in ours], [h[0] for h in his]
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        n = 0
        cnt = {}
        def add(i, j):
            nonlocal n
            n += 1
            og = ours[i][0] if i is not None else ''
            hg = his[j][0] if j is not None else ''
            ov = val(og, key, ext) if og else ''
            hv = his[j][1] if j is not None else ''
            if og and hg and og != hg: ver = 'transcription differs'
            elif not hg: ver = 'ours only'
            elif not og: ver = 'his only'
            elif ov.rstrip('*') == hv: ver = 'agree'
            elif hv == '·' and ov != '·': ver = 'ours only'
            elif ov == '·' and hv != '·': ver = 'his only'
            else: ver = 'key differs'
            cnt[ver] = cnt.get(ver, 0) + 1
            wid = ours[i][1] if i is not None else ''
            note = RECHECK.get(wid, '') if ver == 'transcription differs' else ''
            rows.append(f'{item}\t{n}\t{og}\t{hg}\t{ov}\t{hv}\t{ver}\t{wid}\t{note}')
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
                for k in range(i2 - i1): add(i1 + k, j1 + k)
            else:
                for k in range(max(i2 - i1, j2 - j1)):
                    add(i1 + k if i1 + k < i2 else None, j1 + k if j1 + k < j2 else None)
        summary[item] = cnt
    (HERE / 'comparison.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    for k, v in summary.items(): print(k, v)


if __name__ == '__main__':
    main()
