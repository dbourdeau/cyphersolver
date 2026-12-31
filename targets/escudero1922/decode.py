#!/usr/bin/env python3
"""Decrypt our transcription of the three 1922 Escudero letters with the key held in targets/escudero1921.

Reads transcription.txt (letter, word id, units, as typed, context) and ../escudero1921/key.tsv (sign TAB value).
Writes decryption.txt (one line per cipher word: letter, id, units, mechanical value) and words_<item>.txt
(the cipher words of each letter, one per line, for docs/_check_profile.py --measure).
A unit the key does not hold is written as '·'. A unit marked '?' is decoded from its reading and flagged; '|' marks a line break inside a word.
  python decode.py          write the files
  python decode.py --check  confirm the files are current
"""
import pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = HERE.parent / 'escudero1921' / 'key.tsv'


def load_key():
    k = {}
    for line in KEY.read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            s, v = line.split('\t')[:2]
            k[s.strip()] = v.strip()
    return k


def load_ext():
    k = {}
    for line in (HERE / 'key_extension.tsv').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            s, v = line.split('\t')[:2]
            k[s.strip()] = v.strip()
    return k


def load_words():
    out = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            item, wid, units, typed, ctx = line.split('\t')
            out.append((item, wid, units.split(), typed, ctx))
    return out


def norm(u):
    u = u.rstrip('?')
    return str(int(u)) if u.isdigit() and int(u) >= 10 else u


def norm_ext(u):
    return u.rstrip('?').replace('I', '1').replace('O', '0') if any(c.isdigit() for c in u) else u.rstrip('?')


def decode(units, key, ext=None):
    out = ''
    for u in units:
        if u == '|': continue
        v = key.get(norm(u))
        if v is None and ext is not None:
            v = ext.get(norm_ext(u))
            v = f'[{v}]' if v else None
        out += v or '·'
    return out


def build():
    key, ext, words = load_key(), load_ext(), load_words()
    files = {}
    dec = ['# Mechanical decryption of transcription.txt with ../escudero1921/key.tsv (no emendation; · = unit not in the key)',
           '# letter TAB word id TAB units TAB value (held key) TAB value with key_extension.tsv ([..] = extension) TAB doubtful units']
    for item, wid, units, typed, ctx in words:
        doubt = ' '.join(u for u in units if u.endswith('?'))
        dec.append(f'{item}\t{wid}\t{" ".join(units)}\t{decode(units, key)}\t{decode(units, key, ext)}\t{doubt}')
        files.setdefault(f'words_{item}.txt', [f'# cipher words of {item}, one per line (from transcription.txt)']).append(
            '-'.join(u.rstrip('?') for u in units if u != '|'))
    files['decryption.txt'] = dec
    return {k: '\n'.join(v) + '\n' for k, v in files.items()}


if __name__ == '__main__':
    out = build()
    if '--check' in sys.argv:
        bad = [k for k, v in out.items() if not (HERE / k).exists() or (HERE / k).read_text(encoding='utf-8') != v]
        print('OK' if not bad else f'stale: {bad}'); sys.exit(1 if bad else 0)
    for k, v in out.items():
        (HERE / k).write_text(v, encoding='utf-8')
    print('wrote', ', '.join(out))
