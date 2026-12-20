"""Decode transcription.txt with ../acciaiuoli1513/key.tsv plus key-hand.tsv (this hand's extra sign names).

    python3 decode.py            # literal output, one row per manuscript line (literal.txt after its header)
    python3 decode.py --tokens   # token = value pairs

Superscript figure on a consonant sign = vowel (1 u, 2 o, 3 i, 4 e, 5 a). The superscript is part of a word sign
(D^n con, M^n nientedimeno). ? = no value; #N = code number. The R-like e, phi and reversed c take no syllable value:
a figure over them is ignored.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VOWEL = {'1': 'u', '2': 'o', '3': 'i', '4': 'e', '5': 'a'}
NO_SYLLABLE = ('ß', 'ϕ', 'O')


def load(path):
    key = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if line and not line.startswith('#'):
            kind, sign, value, *_ = line.split('\t')
            key.setdefault(kind, {})[sign] = value
    return key


def keys():
    key = load(HERE.parent / 'acciaiuoli1513' / 'key.tsv')
    for kind, d in load(HERE / 'key-hand.tsv').items():
        key.setdefault(kind, {}).update(d)
    return key


def value(tok, key):
    if tok.startswith('{'):
        tok = tok[1:].split('}')[0].split('/')[0]
    if tok.isdigit() and len(tok) > 1:
        return '#' + tok
    if tok in key.get('word', {}):
        return key['word'][tok].replace(' ', '')
    if '^' in tok:
        base, sup = tok.split('^', 1)
        if base in NO_SYLLABLE:
            return key['bare'].get(base)
        if base in key.get('base', {}) and sup in VOWEL:
            return key['base'][base] + VOWEL[sup]
        return None
    return key.get('bare', {}).get(tok)


def main():
    key = keys()
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        label, *toks = line.split()
        vals = [value(t, key) for t in toks]
        if '--tokens' in sys.argv:
            print(label, ' '.join(f'{t}={v or "?"}' for t, v in zip(toks, vals)))
        else:
            print(label, ' '.join(v if v is not None else '?' for v in vals))


if __name__ == '__main__':
    main()
