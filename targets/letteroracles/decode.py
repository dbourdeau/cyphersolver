"""Letter-table oracles: apply the rule written beside each table (every nth letter, from the first cell) and compare the copies.

    python -X utf8 targets/letteroracles/decode.py

One line of a transcription file is one row of the table, right to left. A cell with lam-alif counts as one letter. '?' = smudged.
"""
import os, collections
H = os.path.dirname(os.path.abspath(__file__))
STEP = {'2684': 6, '4839': 5, '2631a': 5, '2631b': 10, '2631c': 9, '6998': 9}
def cells(n):
    return open(os.path.join(H, 'transcription_%s.txt' % n), encoding='utf8').read().split()
def answers(n):
    c = cells(n); return [c[k::STEP[n]] for k in range(STEP[n])]
def main():
    out = []
    for n, s in STEP.items():
        c = cells(n); a = answers(n)
        print(n, len(c), 'cells, step', s, '; letters per answer', sorted({len(x) for x in a}), '; distinct', len(set(c) - {'?'}))
        with open(os.path.join(H, 'decryption_%s.txt' % n), 'w', encoding='utf8', newline='\n') as f:
            for k, x in enumerate(a, 1):
                f.write('%d %s\n' % (k, ' '.join(x))); print(' ', k, ''.join(x))
    for a, b in (('4839', '2631a'), ('2631c', '6998')):
        x, y = cells(a), cells(b); d = [(i + 1, p, q) for i, (p, q) in enumerate(zip(x, y)) if p != q]
        print(a, 'and', b, ':', len(x), len(y), 'cells;', len(d), 'differ', d)
if __name__ == '__main__': main()
