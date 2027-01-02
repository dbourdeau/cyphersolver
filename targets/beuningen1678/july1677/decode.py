#!/usr/bin/env python3
"""Resolution of 20 July 1677 (NL-HaNA 1.01.02 inv. 3967): the numbers read with the code book and set beside the clear draft.
Usage: python3 decode.py [--check]     writes decryption.txt, or compares with it.
First with the values that stood in this folder before (../key.tsv, ../april1678/key_additions.tsv), then with key_additions.tsv too.
A word agrees when it is the word of the draft, whatever the spelling (aan/aen, niemand/nyemant) or the abbreviation (gem. for
gemelte). Words spelled letter by letter must agree in every letter; v and u, i and y, be- and by-, d and t at the end and a last -e are
counted alike."""
import difflib, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent

def table(*files):
    k = {}
    for f in files:
        for l in (H / f).read_text(encoding='utf-8').splitlines()[1:]:
            p = l.split('\t')
            if len(p) > 1: k.setdefault(p[0], p[1])
    return k

def norm(w):
    w = re.sub(r'[^a-z]', '', w.lower().replace('ij', 'y'))
    for a, b in (('ae', 'aa'), ('y', 'i'), ('v', 'u'), ('ck', 'k'), ('gh', 'g'), ('ie', 'i')): w = w.replace(a, b)
    return re.sub(r'd$', 't', re.sub(r'^c', 'k', w))

def read(k, c):
    c, _, end = c.partition('^')
    t = c.split(',')
    if any(x not in k for x in t): return None
    return ''.join(k[x] for x in t) + end

def agrees(c, v, w):
    if len(c.split(',')) > 2:
        x, y = (re.sub(r'^bi', 'be', norm(t)) for t in (v, w))
        return x == y or x + 'e' == y
    if re.search(r'[.:^]', w) or ':' in v:
        a, b = (norm(re.split(r'[.:^]', x.replace('S:', 'syne'))[0]) for x in (v, w))
        a, b = a.replace('hoogst', 'hoog'), b.replace('hoogst', 'hoog')
        if v.startswith('Hoogh') or w.startswith('Hoogh'): return v.startswith('Hoogh') and w.startswith('Hoogh')
        return a[:3] == b[:3]
    a, b = norm(v), norm(w)
    return a == b or a[0] == b[0] and difflib.SequenceMatcher(None, a, b).ratio() >= .7

def main():
    old = table('../key.tsv', '../april1678/key_additions.tsv')
    new = {**table('key_additions.tsv'), **old}
    rows = [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    out, n = ['line\tcipher\tvalues known before\tcode book\tword in the clear draft\tagrees'], [0, 0, 0, 0]
    for line, c, w in rows:
        a, b = read(old, c), read(new, c)
        ok = b is not None and agrees(c, b, w)
        n[0] += 1; n[1] += a is not None; n[2] += a is not None and agrees(c, a, w); n[3] += ok
        out.append('\t'.join([line, c, a or '-', b or '-', w, 'yes' if ok else 'no']))
    out.append(f'# {n[0]} words; with the values known before {n[1]} words have a value, {n[2]} agree; with the code book {n[3]} agree')
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    t = main()
    if '--check' in sys.argv:
        same = (H / 'decryption.txt').read_text(encoding='utf-8') == t
        print(t.splitlines()[-1]); print('decryption.txt is current' if same else 'decryption.txt DIFFERS'); sys.exit(not same)
    (H / 'decryption.txt').write_text(t, encoding='utf-8'); print(t.splitlines()[-1])
