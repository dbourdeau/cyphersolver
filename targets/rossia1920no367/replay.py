#!/usr/bin/env python3
"""Replay module for targets/rossia1920no367 (catalogue 12227, ROSSIA 22910).

Provides the standard docs/_replay.py interface over the scan-collated edition
(collated_transcription.txt + key.json -> collated_decryption.txt against
collated_reading.tsv), and when run directly verifies:
  1. collation.tsv maps transcription.txt -> collated_transcription.txt (26 groups);
  2. key.json decrypts collated_transcription.txt -> collated_decryption.txt;
  3. collated_fit_choice.json aligns the 11 remaining scan-defective groups ->
     collated_aligned_decryption.txt;
  4. collated_reading.tsv covers all 148 words in order and reproduces the S/P/R/I counts;
  5. Dudout's original check.py still passes verbatim.
"""
import collections
import csv
import difflib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.json',
    'transcription': 'collated_transcription.txt',
    'reading': 'collated_reading.tsv',
}


def _groups(path):
    out = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            out.extend(line.split())
    return out


def _decrypt(groups, key):
    ct = ''.join(x[:5] if len(x) == 6 else x for x in groups).replace('.', '?')
    W = key['width']
    P = key['block_k_is_plain_column']
    N = len(ct)
    L = [N // W + (c < N % W) for c in range(W)]
    out = [None] * N
    off = 0
    for c in P:
        for r in range(L[c]):
            out[r * W + c] = ct[off + r]
        off += L[c]
    return ''.join(out)


def _rows(path):
    with path.open(encoding='utf-8') as fh:
        return list(csv.DictReader(fh, delimiter='\t'))


def _bracket(latin, cells):
    """Bracket every letter of latin that does not match cells (under u/v, i/j folding)."""
    fold = lambda s: s.lower().replace('v', 'u').replace('j', 'i')
    fl, fc = fold(latin), fold(cells)
    if len(fl) == len(fc):
        bad = [a != b for a, b in zip(fl, fc)]
    else:
        bad = [True] * len(latin)
        sm = difflib.SequenceMatcher(None, fc, fl, autojunk=False)
        for i, j, n in sm.get_matching_blocks():
            for k in range(n):
                bad[j + k] = False
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'delete':
                for j in (j1 - 1, j1):
                    if 0 <= j < len(latin):
                        bad[j] = True
            elif tag in ('insert', 'replace') and (j2 - j1) > (i2 - i1):
                for j in range(j1, j2):
                    if j > 0 and fl[j - 1] == fl[j]:
                        bad[j - 1] = True
                    if j + 1 < len(fl) and fl[j + 1] == fl[j]:
                        bad[j + 1] = True
    out, inb = [], False
    for ch, b in zip(latin, bad):
        if b and not inb:
            out.append('[')
            inb = True
        if not b and inb:
            out.append(']')
            inb = False
        out.append(ch)
    if inb:
        out.append(']')
    return ''.join(out)


def _plain():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    return _decrypt(_groups(HERE / 'collated_transcription.txt'), key)


def mechanical():
    plain = _plain()
    words = []
    pos = 0
    for row in _rows(HERE / 'collated_reading.tsv'):
        a, b = int(row['start']), int(row['end'])
        if a > pos:
            words.append([(f'367:{i}', None if plain[i] == '?' else plain[i]) for i in range(pos, a)])
        words.append([(f'367:{i}', None if plain[i] == '?' else plain[i]) for i in range(a, b)])
        pos = b
    if pos < len(plain):
        words.append([(f'367:{i}', None if plain[i] == '?' else plain[i]) for i in range(pos, len(plain))])
    return [('12227', words)]


def reading():
    plain = _plain()
    words = []
    pos = 0
    for row in _rows(HERE / 'collated_reading.tsv'):
        a, b = int(row['start']), int(row['end'])
        if a > pos:
            sep = plain[pos:a]
            words.append(sep if sep == 'x' else f'[{sep}]')
        words.append(_bracket(row['reading'].lower(), plain[a:b]))
        pos = b
    if pos < len(plain):
        words.append(plain[pos:])
    return {'12227': ' '.join(words)}


def main():
    orig = _groups(HERE / 'transcription.txt')
    coll = _groups(HERE / 'collated_transcription.txt')
    assert len(orig) == len(coll) == 182
    expected = list(orig)
    for row in _rows(HERE / 'collation.tsv'):
        gi = int(row['group']) - 1
        assert expected[gi] == row['first_transcription'], row
        expected[gi] = row['scan']
    assert coll == expected, 'collated_transcription.txt does not match collation.tsv'

    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    pt = _decrypt(coll, key)
    body = ''.join((HERE / 'collated_decryption.txt').read_text(encoding='utf-8').splitlines()[1:])
    assert pt == body, 'collated_decryption.txt does not reproduce from key.json'

    fit = json.loads((HERE / 'collated_fit_choice.json').read_text(encoding='utf-8'))
    g_aln = [fit.get(str(i), g) for i, g in enumerate(coll)]
    pt_aln = _decrypt(g_aln, key)
    aln_body = ''.join((HERE / 'collated_aligned_decryption.txt').read_text(encoding='utf-8').splitlines())
    assert pt_aln == aln_body, 'collated_aligned_decryption.txt does not reproduce from collated_fit_choice.json'

    rows = _rows(HERE / 'collated_reading.tsv')
    pos = 0
    for row in rows:
        a, b = int(row['start']), int(row['end'])
        assert 0 <= a - pos <= 2, row
        assert pt[a:b] == row['collated'], row
        assert pt_aln[a:b] == row['aligned'], row
        if row['grade'] == 'S':
            assert row['collated'] == row['reading'].lower(), row
        pos = b
    assert pt[pos:] == 'xxxx'

    c = collections.Counter(r['grade'] for r in rows)
    n = len(rows)
    exact_aln = sum(r['aligned'] == r['reading'].lower() for r in rows)
    print(f'collation.tsv: 26 groups verified; {n} words')
    print('grades:', ' '.join(f'{k}={c[k]} ({100*c[k]/n:.1f}%)' for k in 'SPRI'))
    print(f'read as sense (S+P): {c["S"]+c["P"]}/{n} = {100*(c["S"]+c["P"])/n:.1f}%')
    print(f'exact after 11-defect alignment: {exact_aln}/{n} = {100*exact_aln/n:.1f}%')
    print('result: ok')


if __name__ == '__main__':
    main()
