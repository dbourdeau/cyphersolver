"""Decrypt the Lombard radio message (Vercors -> SOE F Section, 23 June 1944) with the two recovered keys.

Usage: python decrypt.py            (prints the unedited decryption of transcription.txt)
Double columnar transposition, irregular grids (long columns on the left), ties in a keyword read left to right.
Decryption undoes K2 first, then K1.
"""
import os, re

K1_TEXT = "NATURECOULEURSLELECOUCHERTOUT"   # Albertelli's poem key, as corrected by Thomas (Cipherbrain, 14 Jan 2022)
# K2: 31 columns, recovered as a permutation; reading order of the columns, numbered from 0. Literal text unknown.
K2_ORDER = [5, 9, 3, 20, 0, 12, 17, 25, 28, 4, 26, 24, 27, 14, 16, 10, 18, 7, 15, 23, 1, 13, 22, 29, 2, 6, 11, 19, 30, 21, 8]


def order(key):
    if isinstance(key, str):
        return sorted(range(len(key)), key=lambda i: (key[i], i))
    return list(key)


def dec(text, key):
    o = order(key); k = len(o); n = len(text)
    full, extra = divmod(n, k)
    lens = [full + (1 if c < extra else 0) for c in range(k)]
    cols = [None] * k; p = 0
    for c in o:
        cols[c] = text[p:p + lens[c]]; p += lens[c]
    return ''.join(cols[c][r] for r in range(full + 1) for c in range(k) if r < len(cols[c]))


def body(path):
    lines = [l for l in open(path, encoding='utf-8') if not l.startswith('#')]
    s = re.sub('[^A-Z]', '', ''.join(lines))
    assert s.startswith('WMDAQSGBEZ') and s.endswith('WMDAQ'), 'indicator and identification group expected'
    b = s[10:-5]
    assert len(b) == 320, len(b)
    return b


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    print(dec(dec(body(os.path.join(here, 'transcription.txt')), K2_ORDER), K1_TEXT))
