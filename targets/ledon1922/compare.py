#!/usr/bin/env python3
"""Compare our transcription and decryption unit by unit with George Lasry's groups (his file of 30 Dec 2026,
research/ww1ciphers_lasry_2026-12-30b/records.json). Writes comparison.tsv.
Units are two-figure numbers; '=' separators are left out. Columns: letter, unit index, our group, his group,
our value (held key; [..] = period gloss, key_gloss.tsv), his value, verdict, our word id, re-check note."""
import json, pathlib, difflib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import decode as D

LETTERS = {'DCXXI.7.651.1': '15933', 'DCXXI.7.659.2': '15936'}
RECHECK = {('DCXXI.7.651.1', 20): 'ours: 76 at 5x, the curved top of a 6, unlike the flat-topped 5 of 15, 25, 35 on the same sheet; the same cell (76, 86) stands for v in 659.01, which his groups leave unread'}


def his_units(mid):
    recs = json.loads((ROOT / 'research/ww1ciphers_lasry_2026-12-30b/records.json').read_text(encoding='utf-8'))
    g = next(r for r in recs if r['mid'] == mid)['fields']['Groups (unit=value, · = not read)']
    out = []
    for tok in g.split():
        u, v = tok.rsplit('=', 1)
        out.append((u.replace('(?)', '').replace('I', '1').replace('O', '0'), v))
    return out


def main():
    _, cells = D.load_cells(); gloss = D.load_gloss()
    rows = ['letter\tunit\tour group\this group\tour value\this value\tverdict\tword id\trecheck']
    for item, mid in LETTERS.items():
        ours = [(u.rstrip('?'), wid) for (it, wid, units, _, _) in D.load_words() if it == item for u in units if u != '=']
        his = his_units(mid)
        sm = difflib.SequenceMatcher(None, [o[0] for o in ours], [h[0] for h in his], autojunk=False)
        n, cnt = 0, {}
        def add(i, j):
            nonlocal n
            n += 1
            og = ours[i][0] if i is not None else ''
            hg, hv = his[j] if j is not None else ('', '')
            ov = D.value(og, cells, gloss) if og else ''
            if og and hg and og != hg: ver = 'transcription differs'
            elif not hg: ver = 'ours only'
            elif not og: ver = 'his only'
            elif ov == hv: ver = 'agree'
            elif ov.startswith('[') and ov.strip('[]') == hv: ver = 'his only (ours from period gloss)'
            elif hv == '·': ver = 'ours only'
            elif ov == '·': ver = 'his only'
            else: ver = 'key differs'
            cnt[ver] = cnt.get(ver, 0) + 1
            wid = ours[i][1] if i is not None else ''
            rows.append(f'{item}\t{n}\t{og}\t{hg}\t{ov}\t{hv}\t{ver}\t{wid}\t{RECHECK.get((item, n), "")}')
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
                for k in range(i2 - i1): add(i1 + k, j1 + k)
            else:
                for k in range(max(i2 - i1, j2 - j1)):
                    add(i1 + k if i1 + k < i2 else None, j1 + k if j1 + k < j2 else None)
        print(item, cnt)
    (HERE / 'comparison.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
