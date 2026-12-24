#!/usr/bin/env python3
"""rossia1920no367 (catalogue 12227): rebuild and check every derived file.

1. transcription.txt -> frozen cleaning (6th letter of a 6-letter group dropped; '.' kept as a joker)
   -> must equal verification/ct367.txt (SHA-256 863e14c0...).
2. key.json (block k of the wire is plain column block_k_is_plain_column[k], width 26, 910 cells)
   -> must give decryption.txt (35 rows of 26).
3. fit_choice.json (reading aid, made after the measure by fit.py) -> fitted_decryption.txt.
4. reading.tsv: every letter of decryption.txt is in a word or a separator, in order; the word counts.

    python targets/rossia1920no367/check.py
"""
import collections, csv, hashlib, json, os, re
H = os.path.dirname(os.path.abspath(__file__))
def p(*a): return os.path.join(H, *a)

def groups():
    g = []
    for line in open(p('transcription.txt'), encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            g += line.split()
    return g

def clean(g):
    return ''.join(x[:5] if len(x) == 6 else x for x in g)

def dec(ct, key):
    W = key['width']; P = key['block_k_is_plain_column']; N = len(ct)
    L = [N // W + (c < N % W) for c in range(W)]; out = [None] * N; off = 0
    for c in P:
        for r in range(L[c]): out[r * W + c] = ct[off + r]
        off += L[c]
    return ''.join(out)

def rows(s, W=26): return '\n'.join(s[i:i + W] for i in range(0, len(s), W))

def main():
    g = groups(); assert len(g) == 182, len(g)
    ct = clean(g); frozen = open(p('verification', 'ct367.txt')).read()
    assert ct == frozen, 'cleaned transcription differs from the frozen ciphertext'
    print('ciphertext', len(ct), 'letters, sha256', hashlib.sha256(frozen.encode()).hexdigest())
    key = json.load(open(p('key.json')))
    pt = dec(ct, key).replace('.', '?')
    body = ''.join(open(p('decryption.txt')).read().split('\n')[1:])
    assert pt == body, 'decryption.txt does not follow from key.json'
    print('decryption.txt reproduces from key.json')
    fit = json.load(open(p('fit_choice.json')))
    g2 = [fit.get(str(i), x[:5] if len(x) == 6 else x) for i, x in enumerate(g)]
    fpt = dec(''.join(g2).replace('.', '?'), key)
    assert rows(fpt) + '\n' == open(p('fitted_decryption.txt')).read(), 'fitted_decryption.txt differs'
    print('fitted_decryption.txt reproduces from fit_choice.json;', sum(a != b for a, b in zip(pt, fpt)), 'cells differ from the frozen decryption')
    T = list(csv.DictReader(open(p('reading.tsv'), encoding='utf-8'), delimiter='\t'))
    pos = 0; seps = []
    for t in T:
        f = t['frozen'].replace('|', ''); j = body.find(f, pos)
        assert 0 <= j - pos <= 3, ('word not in order', t)
        if j > pos: seps.append(body[pos:j])
        pos = j + len(f)
    assert set(''.join(seps) + body[pos:]) <= set('x?pg'), (seps, body[pos:])
    c = collections.Counter(t['grade'] for t in T); n = len(T)
    print('words', n, ' '.join('%s %d (%.1f%%)' % (k, c[k], 100 * c[k] / n) for k in 'SPRI'))
    print('read as sense (sure + probable): %d of %d = %.1f%%' % (c['S'] + c['P'], n, 100 * (c['S'] + c['P']) / n))
    print('result: ok')

if __name__ == '__main__':
    main()
