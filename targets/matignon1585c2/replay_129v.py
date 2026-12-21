"""Replay of the one holdout measurement (f. 129v) and of the unedited decryption.

    python replay_129v.py            # checks; prints a summary; exit 1 on a mismatch
    python replay_129v.py --write    # also (re)writes decryption.txt

Applies key_6pages.json (the table frozen before the holdout was decoded) to transcription_working.txt, sign by
sign, nothing corrected. Where readers A and B disagree the file reads <A|B>; reader A's label is taken, reader B's
for the second count. Separator dots and blanks ('.', '-') are dropped; a sign with no value in the key is '?'.
Compares the f. 129v output with holdout_129v.json (decode_A) and recomputes the character agreement with the
reference stored there (1 - Levenshtein / reference length, '#' in the reference matching any one letter). Standard library only. The 200 shuffled-table
witnesses (seed 1585) are not replayed here: their code was not kept; their result is in holdout_129v.json.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VAR = re.compile(r'<([^|>]*)\|([^>]*)>')


def lev(a, b):
    """Levenshtein distance; '#' in b (an unread letter of the reference) matches any one character."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y and y != '#')))
        prev = cur
    return prev[-1]


def pages(side):
    """{page: [[labels of line 1], ...]} for reader A (side 0) or B (side 1)."""
    out = {}
    for l in open(os.path.join(HERE, 'transcription_working.txt'), encoding='utf-8'):
        if l.startswith('#') or ':' not in l:
            continue
        lab, body = l.split(':', 1)
        body = VAR.sub(lambda m: m.group(1 + side), body)
        out.setdefault(lab.split('.')[0], []).append([t for t in body.split() if t not in ('.', '-')])
    return out


def main():
    key = json.load(open(os.path.join(HERE, 'key_6pages.json'), encoding='utf-8'))
    hold = json.load(open(os.path.join(HERE, 'holdout_129v.json'), encoding='utf-8'))
    ok = True
    res = {}
    for side, name in ((0, 'A'), (1, 'B')):
        pg = pages(side)
        flat = [t for line in pg['129v'] for t in line]
        dec = ''.join(key.get(t, '?') for t in flat)
        ref = hold['ref']
        agree = 1 - lev(dec, ref) / len(ref)
        res[name] = (len(flat), agree, dec)
    print('f. 129v reader A: %d signs, agreement %.4f (stored %.4f)' % (res['A'][0], res['A'][1], hold['char_agreement_A']))
    print('f. 129v reader B: %d signs, agreement %.4f (stored %.4f)' % (res['B'][0], res['B'][1], hold['char_agreement_B']))
    if res['A'][2] != hold['decode_A'] or res['A'][0] != hold['n_signs_A']:
        print('MISMATCH: decode of f. 129v differs from holdout_129v.json decode_A'); ok = False
    if abs(res['A'][1] - hold['char_agreement_A']) > 5e-5 or abs(res['B'][1] - hold['char_agreement_B']) > 5e-5:
        print('MISMATCH: agreement differs from the stored value'); ok = False
    if '--write' in sys.argv:
        pg = pages(0)
        with open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8') as f:
            f.write('# Unedited output of key_6pages.json on transcription_working.txt (reader A labels), sign by sign. '
                    '? = no value in the key. Pages 128r-131r, one line per transcribed line.\n')
            f.write('# f. 129v is the held-out page: the key had not seen it.\n')
            for p, lines in pg.items():
                for i, line in enumerate(lines, 1):
                    f.write('%s.%02d: %s\n' % (p, i, ''.join(key.get(t, '?') for t in line)))
    print('replay', 'OK' if ok else 'FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
