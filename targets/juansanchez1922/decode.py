#!/usr/bin/env python3
"""Decrypt our transcription of DCXXI.7.677.2 with key.tsv (the Juan Sánchez key, 8..32 = a..z without k, w).
Writes decryption.txt and words_DCXXI.7.677.2.txt.   python decode.py [--check]"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
ITEM = 'DCXXI.7.677.2'


def key():
    k = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t'); k[f[0]] = f[1]
    return k


def load_words():
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            f = line.split('\t'); out.append((f[0], f[1], f[2].split(), f[3]))
    return out


def build():
    K = key()
    dec = ['# Mechanical decryption of transcription.txt with key.tsv (· = sign not in the key)',
           '# letter TAB word id TAB units TAB value']
    words = [f'# cipher words of {ITEM}, one per line (from transcription.txt)']
    for item, wid, units, typed in load_words():
        dec.append(f'{item}\t{wid}\t{" ".join(units)}\t{"".join(K.get(u, "·") for u in units)}')
        words.append('-'.join(units))
    return {'decryption.txt': '\n'.join(dec) + '\n', f'words_{ITEM}.txt': '\n'.join(words) + '\n'}


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        bad = [k for k, v in out.items() if (HERE / k).read_text(encoding='utf-8') != v]
        print('OK' if not bad else f'stale: {bad}'); sys.exit(1 if bad else 0)
    for k, v in out.items(): (HERE / k).write_text(v, encoding='utf-8')
    print('wrote', ', '.join(out))
