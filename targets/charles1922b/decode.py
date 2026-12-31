#!/usr/bin/env python3
"""Decrypt our transcription of DCXXI.7.660.2 with the keys held in this repository.

The assignment named targets/charles1922; its table does not read this letter (see NOTES.md), and the table of
targets/carlos1924 ("Carlos" = Charles) does. Both are applied, side by side:
  C  ../charles1922/key.tsv
  K  ../carlos1924/key.tsv, with the three values ../carlos1924/beling/key.tsv adds (46 = y, 59 = c, 98 = h)
Writes decryption.txt and words_DCXXI.7.660.2.txt.   python decode.py [--check]
"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ITEM = 'DCXXI.7.660.2'


def load(p):
    k = {}
    for line in p.read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            if f[1].strip() not in ('·', '-', ''): k[f[0].strip()] = f[1].strip()
    return k


def keys():
    C = load(HERE.parent / 'charles1922' / 'key.tsv')
    K = load(HERE.parent / 'carlos1924' / 'key.tsv')
    for s, v in load(HERE.parent / 'carlos1924' / 'beling' / 'key.tsv').items():
        K.setdefault(s, v)
    return C, K


def load_words():
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t')
            out.append((f[0], f[1], f[2].split(), f[3], f[4]))
    return out


def build():
    C, K = keys()
    dec = ['# Mechanical decryption of transcription.txt (· = sign not in the key)',
           '# letter TAB word id TAB units TAB value by ../charles1922/key.tsv TAB value by ../carlos1924 (+ beling) TAB doubtful units']
    words = [f'# cipher words of {ITEM}, one per line (from transcription.txt)']
    for item, wid, units, typed, ctx in load_words():
        c = ''.join(C.get(u.rstrip('?'), '·') for u in units)
        k = ''.join(K.get(u.rstrip('?'), '·') for u in units)
        dec.append(f'{item}\t{wid}\t{" ".join(units)}\t{c}\t{k}\t{" ".join(u for u in units if u.endswith("?"))}')
        words.append('-'.join(u.rstrip('?') for u in units))
    return {'decryption.txt': '\n'.join(dec) + '\n', f'words_{ITEM}.txt': '\n'.join(words) + '\n'}


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        bad = [k for k, v in out.items() if (HERE / k).read_text(encoding='utf-8') != v]
        print('OK' if not bad else f'stale: {bad}'); sys.exit(1 if bad else 0)
    for k, v in out.items(): (HERE / k).write_text(v, encoding='utf-8')
    print('wrote', ', '.join(out))
