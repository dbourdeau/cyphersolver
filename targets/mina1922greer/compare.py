#!/usr/bin/env python3
"""Compare our transcription and decryption of DCXXI.4.420.2 unit by unit with George Lasry's groups (his file of
30 Dec 2026, research/ww1ciphers_lasry_2026-12-30b/records.json, message 15782). Our value is the held key plus
key_extension.tsv (decode.py column X); the held-key value is in the last column. Writes comparison.tsv."""
import json, pathlib, difflib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import decode as D


def main():
    H, X = D.keys()
    ours = [(u.rstrip('?'), f'{rid}.{j}') for (_, rid, ws, _) in D.load_runs() for j, units in enumerate(ws, 1) for u in units]
    recs = json.loads((ROOT / 'research/ww1ciphers_lasry_2026-12-30b/records.json').read_text(encoding='utf-8'))
    g = next(r for r in recs if r['mid'] == '15782')['fields']['Groups (unit=value, · = not read)']
    his = [tuple(t.rsplit('=', 1)) for t in g.split()]
    sm = difflib.SequenceMatcher(None, [o[0] for o in ours], [h[0] for h in his], autojunk=False)
    RECHECK = {  # unit: re-check verdict at 4x (ours / his / unresolved)
        1: 'ours: a clogged 8 (blot), as in "gral"; he leaves the group as ?',
        24: 'ours: clogged 8, 18 = v (Severino)',
        30: 'ours: the line ends "Z-3-37-" at 4x (Leal); he has 16 for 3-37',
        31: 'ours: see unit 30',
        52: 'ours: typed 1633 without a hyphen, = 16-33 (t a); he keeps 1633 as one group',
        53: 'ours: see unit 52',
        60: 'unresolved: overtyped blot, 28 or 26; his 2? = 5; our key gives no value to these figures',
        202: 'ours: the mark after 15 is a pencil tick across the hyphen, not a typed 1',
    }
    for u in (59, 63, 64):
        RECHECK[u] = 'his only: his value for a figure group (figures 1, 2, 3, 5 as 24, 25, 26, 28); not in our key, not counted'
    for u in (138, 151, 173, 183, 209, 215, 232):
        RECHECK[u] = 'ours: a typed C, clear at 4x; his groups leave every C out'
    rows = ['letter\tunit\tour group\this group\tour value\this value\tverdict\tword id\theld-key value\tre-check']
    cnt, n = {}, 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        for k in range(max(i2 - i1, j2 - j1)):
            i = i1 + k if i1 + k < i2 else None
            j = j1 + k if j1 + k < j2 else None
            n += 1
            og = ours[i][0] if i is not None else ''
            hg, hv = his[j] if j is not None else ('', '')
            ov = X.get(og, '·') if og else ''
            if og and hg and og != hg: ver = 'transcription differs'
            elif not hg: ver = 'ours only'
            elif not og: ver = 'his only'
            elif ov == hv.lower(): ver = 'agree'
            elif ov == '·': ver = 'his only'
            elif hv == '·': ver = 'ours only'
            else: ver = 'key differs'
            cnt[ver] = cnt.get(ver, 0) + 1
            rows.append(f'DCXXI.4.420.2\t{n}\t{og}\t{hg}\t{ov}\t{hv}\t{ver}\t{ours[i][1] if i is not None else ""}\t{H.get(og, "·") if og else ""}\t{RECHECK.get(n, "")}')
    (HERE / 'comparison.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(n, len(ours), len(his), cnt)


if __name__ == '__main__':
    main()
