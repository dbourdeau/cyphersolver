"""Columnar transposition of AHE 0001/027942 f. 52 (12 January 1937): undo, apply or check the key.

    python3 apply_key.py undo  CIPHER         ciphertext (letters only are used) -> clear
    python3 apply_key.py do    CLEAR          clear -> ciphertext, in groups of ten
    python3 apply_key.py check CIPHER CLEAR   agreement with the clear, and with 200 shuffled ciphertexts
    python3 apply_key.py test                 round trip on an invented sentence

The clear is written in rows of 7 and read down the columns in the order 5 7 1 3 2 6 4.
The archive's texts are not in this folder: type them from the archive's own viewer (body only, no heading or signature).
"""
import random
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


def place(a, b):
    return sum(x == y for x, y in zip(a, b))


def free(a, b):
    """Longest common subsequence."""
    row = [0] * (len(b) + 1)
    for x in a:
        diag = 0
        for j, y in enumerate(b, 1):
            diag, row[j] = row[j], diag + 1 if x == y else max(row[j], row[j - 1])
    return row[-1]


def check(cipher, clear):
    c, p = letters(cipher), letters(clear)
    d = undo(c)
    print('letters: ciphertext', len(c), 'clear', len(p))
    print('place by place', place(d, p), '| free alignment', free(d, p))
    rng, a, b = random.Random(19370112), [], []
    for _ in range(200):
        x = list(c)
        rng.shuffle(x)
        t = undo(''.join(x))
        a.append(place(t, p))
        b.append(free(t, p))
    print('best of 200 shuffled ciphertexts: place by place', max(a), '| free alignment', max(b))


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def main():
    a = sys.argv[1:]
    if a == ['test']:
        for n in range(30, 60):
            t = letters('esta frase es una prueba y no viene de ningun archivo ' * 2)[:n]
            assert undo(do(t)) == t
        print('round trip ok')
    elif len(a) == 2 and a[0] == 'undo':
        print(undo(read(a[1])))
    elif len(a) == 2 and a[0] == 'do':
        t = do(read(a[1]))
        print(' '.join(t[i:i + 10] for i in range(0, len(t), 10)))
    elif len(a) == 3 and a[0] == 'check':
        check(read(a[1]), read(a[2]))
    else:
        sys.exit(__doc__)


main()
