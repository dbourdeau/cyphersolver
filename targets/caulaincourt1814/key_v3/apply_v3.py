#!/usr/bin/env python3
"""Key v3 for AN AF/IV/1676 no. 131 = the frozen key v2 plus changes_v3.tsv. The files of key_v2/ are not touched.

Run: python targets/caulaincourt1814/key_v3/apply_v3.py
Writes key_v3.tsv and n131_decode_v3.txt next to this script and prints the coverage.
"""
import csv, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE.parent
ACTIVE = ('T1', 'T2-single', 'T3')


def rows(p):
    return list(csv.DictReader(p.open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))


def main():
    key = rows(TARGET / 'key_v2' / 'key_frozen_v2.tsv')
    new = {r['code']: r for r in rows(HERE / 'changes_v3.tsv')}
    assert set(new) <= {r['code'] for r in key}
    for r in key:
        c = new.get(r['code'])
        if c:
            r.update(value=c['value'], tier=c['tier'], evidence='v3: ' + c['evidence'])
    head = list(key[0])
    (HERE / 'key_v3.tsv').write_text('\n'.join(['\t'.join(head)] + ['\t'.join(r[h] for h in head) for r in key]) + '\n',
                                     encoding='utf-8', newline='\n')
    val = {r['code']: ('(null)' if r['value'] in ('(nulle)', '∅') else r['value']) for r in key if r['tier'] in ACTIVE}
    prop = {r['code']: r['value'] for r in key if r['tier'] == 'CONTESTED'}
    out = ['# AN AF/IV/1676 no. 131 (25 Feb 1814): decode with key_v3.tsv, written by apply_v3.py. Marks as in',
           '# key_v2/n131_frozen_decode.txt. Decoded, not read. Transcription not checked against an image.', '']
    firm = got = 0
    for line in (TARGET / 'transcriptions' / 'n131_consensus.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(f\S+\s+L\d+):\s*(.*)$', line.strip())
        if not m:
            continue
        w = []
        for t in re.findall(r'\{[^}]+\}|\?\[[^\]]+\]|\S+', m[2]):
            if t.isdigit():
                c = str(int(t)); firm += 1; got += c in val
                w.append(val[c] if c in val else f'[?{prop[c]}]' if c in prop else f'[{c}]')
            elif t.startswith('?['):
                h = sorted({val[c] for c in (str(int(n)) for n in re.findall(r'\d+', t)) if c in val})
                w.append(f'[?->{h[0]}]' if len(h) == 1 else t)
            else:
                w.append(t)
        out.append(f'{m[1]}: ' + ' '.join(w))
    (HERE / 'n131_decode_v3.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print(f'active: {len(val)} of {len(key)} codes, {got} of {firm} firm groups ({got / firm:.1%})')


if __name__ == '__main__':
    main()
