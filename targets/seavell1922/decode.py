#!/usr/bin/env python3
"""Decrypt our transcription of M. Seavell's letter of 5 Nov 1922 with the key held in targets/seavell1923.

Layers, in order (each named in decryption.txt):
  T  ../seavell1923/key.tsv, the number alphabet 04 = a ... 30 = z with 2 = e and 6 = a (proposed there, not validated)
  P  ../seavell1923/letters_1922/key.tsv, its additions 5 = b and the letter signs O H R Y Ñ Q (proposed, one word)
  R  the rule stated in ../seavell1923/letters_1922/README.md (28 Dec 2026): figures 6 ... 0 = a ... g and
     letters Z ... H = h ... z, Ñ counted (proposed there); gives the other figures and letters
  X  key_extension.tsv: ours, signs no key or rule there gives (letters a-g written for figures)
Writes decryption.txt (held key T+P+R, and with X) and words_DCXXI.7.652.2.txt.   python decode.py [--check]
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
S = HERE.parent / 'seavell1923'
ITEM = 'DCXXI.7.652.2'


def rows(p, cols):
    for line in p.read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            yield [f[c].strip() for c in cols]


def layers():
    T = {s: v for k, s, v in rows(S / 'key.tsv', (0, 1, 2)) if k == 'SEA'}
    P = {s: v for s, v in rows(S / 'letters_1922' / 'key.tsv', (0, 1)) if s not in T}
    R = {}
    for i, fig in enumerate('6543210'): R[fig] = 'abcdefg'[i]
    plain = 'hijklmnñopqrstuvwxyz'
    for i, c in enumerate('ZYXWVUTSRQPOÑNMLKJIH'): R[c] = plain[i]
    X = dict(rows(HERE / 'key_extension.tsv', (0, 1)))
    return T, P, R, X


def value(u, L, use_x=True):
    T, P, R, X = L
    u = u.rstrip('?')
    for name, k in (('T', T), ('P', P), ('R', R)) + ((('X', X),) if use_x else ()):
        if u in k: return k[u], name
    return '·', ''


def load_words():
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            out.append((f[0], f[1], f[2].split(), f[3], f[4] if len(f) > 4 else ''))
    return out


def build():
    L = layers()
    dec = ['# Mechanical decryption of transcription.txt; layers T, P, R = held in targets/seavell1923; X = key_extension.tsv (ours)',
           '# letter TAB word id TAB units TAB value (held key T+P+R) TAB value with X ([..] = X) TAB layers used TAB doubtful units']
    words = ['# cipher words of DCXXI.7.652.2, one per line (from transcription.txt)']
    for item, wid, units, typed, ctx in load_words():
        held = ''.join(value(u, L, False)[0] for u in units)
        withx = ''.join((lambda v: f'[{v[0]}]' if v[1] == 'X' else v[0])(value(u, L)) for u in units)
        lay = ''.join(value(u, L)[1] or '·' for u in units)
        dec.append(f'{item}\t{wid}\t{" ".join(units)}\t{held}\t{withx}\t{lay}\t{" ".join(u for u in units if u.endswith("?"))}')
        words.append('-'.join(u.rstrip('?') for u in units))
    return {'decryption.txt': '\n'.join(dec) + '\n', f'words_{ITEM}.txt': '\n'.join(words) + '\n'}


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        bad = [k for k, v in out.items() if (HERE / k).read_text(encoding='utf-8') != v]
        print('OK' if not bad else f'stale: {bad}'); sys.exit(1 if bad else 0)
    for k, v in out.items(): (HERE / k).write_text(v, encoding='utf-8')
    print('wrote', ', '.join(out))
