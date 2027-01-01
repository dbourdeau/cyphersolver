"""Columnar transposition of AHE 0001/027942 f. 112 (26 January 1937): undo or apply the key.

    python3 apply_key.py undo  FILE     ciphertext (letters only are used) -> clear
    python3 apply_key.py do    FILE     clear -> ciphertext, in groups of ten
    python3 apply_key.py test           round trip on an invented sentence

The clear is written in rows of 7 and read down the columns in the order 5 7 1 3 2 6 4.
The archive's texts are not in this folder: type the groups from the archive's own viewer.
"""
import re
import sys
import unicodedata

READ_ORDER = [5, 7, 1, 3, 2, 6, 4]
W = len(READ_ORDER)


def letters(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub('[^a-z]', '', s)


def do(clear):
    p = letters(clear)
    return ''.join(p[c - 1::W] for c in READ_ORDER)


def undo(cipher):
    c = letters(cipher)
    full, extra = divmod(len(c), W)
    cols, at = {}, 0
    for k in READ_ORDER:
        n = full + (k <= extra)  # columns 1..extra are one letter longer when the last row is short
        cols[k] = c[at:at + n]
        at += n
    return ''.join(cols[k][r] for r in range(full + 1) for k in range(1, W + 1) if r < len(cols[k]))


def main():
    if sys.argv[1:] == ['test']:
        for n in range(30, 60):
            t = letters('esta frase es una prueba y no viene de ningun archivo ' * 2)[:n]
            assert undo(do(t)) == t
        print('round trip ok')
        return
    if len(sys.argv) != 3 or sys.argv[1] not in ('do', 'undo'):
        sys.exit(__doc__)
    with open(sys.argv[2], encoding='utf-8') as f:
        s = f.read()
    if sys.argv[1] == 'undo':
        print(undo(s))
    else:
        t = do(s)
        print(' '.join(t[i:i + 10] for i in range(0, len(t), 10)))


main()
