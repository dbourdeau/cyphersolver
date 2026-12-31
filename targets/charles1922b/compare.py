#!/usr/bin/env python3
"""Compare our transcription and decryption of DCXXI.7.660.2 unit by unit with George Lasry's groups (his file of
30 Dec 2026, research/ww1ciphers_lasry_2026-12-30b/records.json, message 15937). Our value is by the carlos1924 table
(decode.py, column K). Writes comparison.tsv."""
import json, pathlib, difflib, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import decode as D


def main():
    C, K = D.keys()
    ours = [(u.rstrip('?'), wid) for (_, wid, units, _, _) in D.load_words() for u in units]
    recs = json.loads((ROOT / 'research/ww1ciphers_lasry_2026-12-30b/records.json').read_text(encoding='utf-8'))
    g = next(r for r in recs if r['mid'] == '15937')['fields']['Groups (unit=value, · = not read)']
    his = [tuple(t.rsplit('=', 1)) for t in g.split()]
    sm = difflib.SequenceMatcher(None, [o[0] for o in ours], [h[0] for h in his], autojunk=False)
    rows = ['letter\tunit\tour group\this group\tour value\this value\tverdict\tword id\tvalue by charles1922']
    cnt, n = {}, 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        for k in range(max(i2 - i1, j2 - j1)):
            i = i1 + k if i1 + k < i2 else None
            j = j1 + k if j1 + k < j2 else None
            n += 1
            og = ours[i][0] if i is not None else ''
            hg, hv = his[j] if j is not None else ('', '')
            ov = K.get(og, '·') if og else ''
            if og and hg and og != hg: ver = 'transcription differs'
            elif not hg: ver = 'ours only'
            elif not og: ver = 'his only'
            elif ov == hv: ver = 'agree'
            elif ov == '·': ver = 'his only'
            elif hv == '·': ver = 'ours only'
            else: ver = 'key differs'
            cnt[ver] = cnt.get(ver, 0) + 1
            rows.append(f'DCXXI.7.660.2\t{n}\t{og}\t{hg}\t{ov}\t{hv}\t{ver}\t{ours[i][1] if i is not None else ""}\t{C.get(og, "·") if og else ""}')
    (HERE / 'comparison.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(n, cnt)


if __name__ == '__main__':
    main()
