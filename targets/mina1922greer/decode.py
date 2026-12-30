#!/usr/bin/env python3
"""Decrypt our transcription of DCXXI.4.420.2 with the Mina key held in this repository.
  H  ../mina1922/key.tsv plus the values ../mina1922/ariza_letters/key.tsv adds (B = d, D = b, C = c, 7 = h, 20 = x ...)
  X  key_extension.tsv (three values from the key's structure; counted apart)
Writes decryption.txt (word by word: held value, value with X) and words_DCXXI.4.420.2.txt.  python decode.py [--check]"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ITEM = 'DCXXI.4.420.2'


def tsv(p, cols):
    out = {}
    for line in p.read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            s, v = f[cols[0]].strip(), f[cols[1]].strip()
            if v and v not in ('·', '-'): out.setdefault(s, v.lower())
    return out


def keys():
    H = tsv(HERE.parent / 'mina1922' / 'key.tsv', (0, 1))
    for s, v in tsv(HERE.parent / 'mina1922' / 'ariza_letters' / 'key.tsv', (1, 2)).items():
        H.setdefault(s, v)
    X = dict(H); X.update(tsv(HERE / 'key_extension.tsv', (0, 1)))
    return H, X


def load_runs():
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            out.append((f[0], f[1], [w.split() for w in f[2].split('|')], f[3]))
    return out


def build():
    H, X = keys()
    dec = ['# Mechanical decryption of transcription.txt (· = sign not in the key; ? = doubtful sign)',
           '# letter TAB word id TAB units TAB held key (mina1922 + ariza_letters) TAB with key_extension.tsv']
    words = [f'# cipher words of {ITEM}, one per line (from transcription.txt; word division ours)']
    for item, rid, ws, ctx in load_runs():
        for j, units in enumerate(ws, 1):
            h = ''.join(H.get(u.rstrip('?'), '·') for u in units)
            x = ''.join(X.get(u.rstrip('?'), '·') for u in units)
            dec.append(f'{item}\t{rid}.{j}\t{" ".join(units)}\t{h}\t{x}')
            words.append('-'.join(u.rstrip('?') for u in units))
    return {'decryption.txt': '\n'.join(dec) + '\n', f'words_{ITEM}.txt': '\n'.join(words) + '\n'}


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        bad = [k for k, v in out.items() if (HERE / k).read_text(encoding='utf-8') != v]
        print('OK' if not bad else f'stale: {bad}'); sys.exit(1 if bad else 0)
    for k, v in out.items(): (HERE / k).write_text(v, encoding='utf-8')
    print('wrote', ', '.join(out))
