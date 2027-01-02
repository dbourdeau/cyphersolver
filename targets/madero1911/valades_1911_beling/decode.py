#!/usr/bin/env python3
"""key.tsv on transcription.txt: writes decryption.txt and words.tsv; --check only compares them. Accents, case and punctuation are ignored."""
import os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))


def text(f):
    with open(os.path.join(HERE, f), encoding='utf-8') as h:
        return h.read()


def load_key():
    return dict(l.split('\t')[:2] for l in text('key.tsv').splitlines() if l and l[0] != '#' and '\t' in l and not l.startswith('pair\t'))


def docs():
    """-> [(id, [printed strings], [(word, pairs)], [repeated pairs])]"""
    out = []
    for l in text('transcription.txt').splitlines():
        p = l.split('\t')
        if l.startswith('@'):
            out.append((p[0][1:], [], [], []))
        elif p[0] == 'as written':
            out[-1][1].extend(p[1].split())
        elif p[0] == 'word':
            out[-1][2].append((p[2], p[1].split()))
            out[-1][3].append(('w', p[1].split()))
        elif p[0] == 'repeated':
            out[-1][3].append(('r', p[1].split()))
    return out


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())


def main():
    k, dec, words = load_key(), [], ['doc\tword\tpairs\tkey gives\tread\texact']
    for d, raw, ws, order in docs():
        joined = ''.join(''.join(p) for _, p in order)
        assert joined.lower() == ''.join(raw).lower(), (d, 'the pairs do not add up to the string as written')
        n = 0
        dec.append('## ' + d)
        for i, (w, ps) in enumerate(ws, 1):
            out = ''.join(k.get(x, '?') for x in ps)
            ok = '?' not in out and fold(out) == fold(w)
            n += ok
            dec.append(f"{' '.join(ps)}\t{out}")
            words.append(f"{d}\t{i}\t{' '.join(ps)}\t{out}\t{w}\t{'yes' if ok else 'no'}")
        print(f'{d}: {n} of {len(ws)} words exact')
    for f, t in (('decryption.txt', dec), ('words.tsv', words)):
        t = '\n'.join(t) + '\n'
        if '--check' in sys.argv:
            assert text(f) == t, f + ' differs'
        else:
            with open(os.path.join(HERE, f), 'w', encoding='utf-8') as h:
                h.write(t)


if __name__ == '__main__':
    main()
