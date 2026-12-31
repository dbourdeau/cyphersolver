"""Rebuild decryption_161.txt and decryption_160.txt from copies/ (written in the review of PR #5642). Standard library only: python3 decode.py [check]
Values: the key and the letter rule of ../doria1582/decode.py, unchanged; then the code words of key-published-codes.tsv;
then the values found with this pair of letters (key-additions.tsv, key-after-measure.tsv).
{x} = code word published before; {{x}} = value found with these two letters; [t] = no value; (sign) = cancelled sign. Nothing is corrected.
"""
import importlib.util
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('d1582', H.parent / 'doria1582' / 'decode.py')
D = importlib.util.module_from_spec(sp)
sp.loader.exec_module(D)


def table(*names):
    t = {}
    for n in names:
        for l in (H / n).read_text(encoding='utf8').splitlines()[1:]:
            if l and l[0] != '#':
                a, b = l.split('\t')[:2]
                t.setdefault(a, b)
    return t


PUB = table('key-published-codes.tsv')
NEW = table('key-additions.tsv', 'key-after-measure.tsv')


def one(t):
    t = t.replace('?', '')
    if t == '[..]':
        return '[..]'
    if '°' in t:
        return '(°)'
    for form in (t, D.canon(t)):
        if form in NEW:
            return '{{' + NEW[form] + '}}'
        if form in PUB:
            return '{' + PUB[form] + '}'
        one_ = form.replace('^', '')          # ^ on a code word = plural
        if '^' in form and one_ in NEW:
            return '{{' + NEW[one_] + '}}s'
        if '^' in form and one_ in PUB:
            return '{' + PUB[one_] + '}s'
    return D.value(D.canon(t)) or f'[{t}]'


def show(t):
    return t if t[0] == '<' else ''.join(one(y) for y in t.split('_'))


def text(files):
    o = []
    for f in files:
        for l in (H / 'copies' / f'{f}.txt').read_text(encoding='utf8').splitlines():
            n, body = l.split('\t')
            o.append((n if f == 'c' else f'{f}-{n}') + '\t' + ' '.join(show(t) for t in body.split()))
    return '\n'.join(o) + '\n'


if __name__ == '__main__':
    for name, files in (('decryption_161.txt', ('b1', 'b2', 'b3', 'b4')), ('decryption_160.txt', ('c',))):
        f = H / name
        if sys.argv[1:] == ['check']:
            print(name, 'same' if f.read_text(encoding='utf8') == text(files) else 'DIFFERENT')
        else:
            f.write_text(text(files), encoding='utf8', newline='\n')
