"""Do the numbers of this key have the same values in the keys of targets/ralamb1657 ?"""
from common import HERE, load_key, norm
here = {k: v for k, v in load_key('key.tsv').items() if k.isdigit() and v != '?'}
for f in ('key.tsv', 'key_extended.tsv', 'key_063.tsv'):
    p = HERE.parent / 'ralamb1657' / f; other = {}
    for l in p.read_text(encoding='utf-8').splitlines():
        c = l.split('\t')
        if c[0].isdigit() and len(c) > 1 and len(c[1].rstrip('?')) == 1: other[c[0]] = c[1]
    both = sorted((k for k in here if k in other), key=int)
    print(f, len(both), 'shared numbers,', sum(norm(here[k]) == norm(other[k]) for k in both), 'with the same value:', ' '.join(f'{k}={here[k]}/{other[k]}' for k in both))
