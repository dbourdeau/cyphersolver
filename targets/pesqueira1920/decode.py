"""MASTUERZO columnar transposition: apply the key to transcription.txt (standard library only).

Key word MASTUERZO, order figures 3 1 6 7 8 2 5 9 4 (key sheet: MX CM_FCE_0011_2654_2_3, PDF p. 32). The clear text
is written in rows of nine under the key word, in blocks of five rows (45 letters), padded with X; each column is
sent as one group of five, in the order of the figures (column 2 first, then 6, 1, 9, 7, 3, 4, 5, 8).

Corrections, every one listed here (FIX): a group lost in sending is put back as '.....' at the place named; a struck
group (~struck) is skipped. Blocks whose groups are not all five letters long (telegraph splits) are joined and cut
again into nine equal columns when the length allows. The short last block of 184B is four columns (see LAST).

    python decode.py            prints each message, one block per line
    python decode.py --text     prints the running text of each message (decryption.txt is this output)
"""
import sys
from pathlib import Path
HERE = Path(__file__).parent
ORDER = [1, 5, 0, 8, 6, 2, 3, 4, 7]       # column (0-8) receiving the 1st, 2nd ... group of a block
FIX = {'B': {36: 7}}                      # message: {index of the block's first group: position (0-8) of the lost group}
LAST = {'E': [4, 5, 6, 7]}                # short last block written in these columns, groups in column order 5,6,4,7


def messages():
    M, k = {}, None
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('@'):
            k = l[1:].split()[0]; M[k] = []
        elif l.strip() and not l.startswith('#') and k:
            M[k] += [g for g in l.split() if not g.startswith('~')]
    return M


def block(gs):
    if any(len(g) != len(gs[0]) for g in gs if g != '.....'):
        s = ''.join(gs)
        if len(s) % 9 == 0:
            n = len(s) // 9; gs = [s[i:i + n] for i in range(0, len(s), n)]
    c = [''] * 9
    for j, g in zip(ORDER, gs): c[j] = g
    r = max(len(x) for x in c)
    return ''.join((c[j] + '?' * r)[i] for i in range(r) for j in range(9))


def short(gs, cols):
    c = dict(zip([cols[1], cols[2], cols[0], cols[3]], gs))
    return ''.join(c[j][i] for i in range(len(gs[0])) for j in cols)


def decode(k, G):
    out, i, fix = [], 0, FIX.get(k, {})
    while i < len(G):
        if i in fix:
            b = G[i:i + 8]; b.insert(fix[i], '.....'); out.append(block(b)); i += 8
        elif k in LAST and len(G) - i < 9:
            out.append(short(G[i:], LAST[k])); i = len(G)
        else:
            out.append(block(G[i:i + 9])); i += 9
    return out


if __name__ == '__main__':
    for k, G in messages().items():
        b = decode(k, G)
        print(f'@{k}')
        print(''.join(b) if '--text' in sys.argv else '\n'.join(b))
