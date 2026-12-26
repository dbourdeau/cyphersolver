"""Derive the cipher alphabet from the text LixRaven names (key_source.txt) and compare it with key.tsv.

The new letters of the passage, in the order in which they first occur, are written under a b c d e f g h i k l m n o p r s t u v w y z.
  python targets/lixraven1782/derive_key.py"""
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
PLAIN = 'abcdefghiklmnoprstuvwyz'          # no j, q, x


def alphabet():
    text = ' '.join(l for l in (HERE / 'key_source.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    part = re.sub('[^a-z]', '', text.split('|')[1].lower().replace('ij', 'y'))
    return ''.join(dict.fromkeys(part))


if __name__ == '__main__':
    key = dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l[0] != '#' and not l.startswith('plain'))
    a, k = alphabet(), ''.join(key[p] for p in PLAIN)
    print('plain    ', PLAIN); print('passage  ', a); print('key.tsv  ', k)
    print('same letters in the same order:', sum(x == y for x, y in zip(a, k)), 'of', len(PLAIN))
    assert a == k
