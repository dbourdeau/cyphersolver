"""count.py: the counts of NOTES.md and profile.json, from the word tables <id>_words.tsv.

    python count.py             totals per letter, and a check that every word counted as read is spelled by its signs
    python count.py --control   the same spelling test with the key's values shuffled among the signs (200 trials)

A word is read when its signs, with the values of key.tsv (codes: codes.tsv), spell it. Letters are compared with u/v, i/j and
y/ij folded. A sign the copies left undecided ({a|b}) may take either value; a sign may also take the value of a look-alike shape
(LOOK: shapes the copyists confuse, listed in signs.md); a word that needs either is "read, doubtful sign" (the counting rule of
the notes: few shapes on the image, a value known from other letters, only one sense). A letter in [ ] is a slip of the writer
corrected from the other manuscript of the same letter (7 March 1635 only). Not read: codes with no value, writer's slips, signs
whose value makes no word. Image-only: read, no doubtful sign, no slip, and counted image-only by the independent recount."""
import os, sys, re, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)
LETTERS = _d.LETTERS
LOOK = {'ℨ': ['&'], '&': ['ℨ'], 'ʒ': ['ℨ', '7'], 'H': ['Ⱡ'], 'Ⱡ': ['H'], 'θ': ['o', '8'], 'o': ['θ', 'σ'], '8': ['θ'], 'σ': ['o'],
        'Ω': ['2'], 'α': ['2'], 'φ': ['ϯ'], 'ϯ': ['φ'], 't': ['τ'], 'τ': ['t'], 'ℓ': ['b'], 'b': ['ℓ']}


def fold(s):
    return s.lower().replace('y', 'ij').replace('j', 'i').replace('v', 'u').replace("'", '')


def rows(x):
    out = []
    for l in open(os.path.join(HERE, x + '_words.tsv'), encoding='utf-8'):
        if l.startswith('#') or l.startswith('n\t'):
            continue
        f = l.rstrip('\n').split('\t')
        out.append(dict(n=int(f[0]), line=f[1], signs=f[2], word=f[3], status=f[4], doubtful=f[5], note=f[6] if len(f) > 6 else ''))
    return out


def alts(tok, k):
    tok = tok.rstrip('*')
    if tok.startswith('{'):
        al = [(s, k[s]) for s in tok[1:-1].split('|') if s in k]
        same = len({v for _, v in al}) == 1          # e.g. {x|χ}: both shapes are g, so not doubtful
        return [(s, v, not same) for s, v in al]
    out = [(tok, k[tok], False)] if tok in k else []
    return out + [(s, k[s], True) for s in LOOK.get(tok, []) if s in k]


def spell(word, signs, k):
    """None if the signs cannot spell the word, else the number of doubtful choices"""
    t = fold(re.sub(r'\[(\w+)\]', lambda m: '_' * len(fold(m.group(1))), word))
    toks = signs.split()
    best = [None]

    def rec(i, j, d):
        if j == len(t) and i == len(toks):
            best[0] = d if best[0] is None else min(best[0], d)
            return
        if i >= len(toks) or j >= len(t):
            return
        if t[j] == '_':
            rec(i + 1, j + 1, d); return
        for s, v, dd in alts(toks[i], k):
            fv = fold(v)
            if t.startswith(fv, j):
                rec(i + 1, j + len(fv), d + dd)
    rec(0, 0, 0)
    return best[0]


def tally(x, k, c, check=True):
    n = rd = io = 0
    errors = []
    for r in rows(x):
        n += 1
        if r['signs'].startswith('('):
            code = re.sub(r'\D', '', r['signs'])
            ok = r['status'] != 'not read'
            if ok and code not in c:
                errors.append((r['n'], 'code without value counted read'))
            if ok:
                rd += 1; io += not r['doubtful']
            continue
        if r['status'] == 'not read':
            continue
        d = spell(r['word'], r['signs'], k)
        if d is None:
            if check:
                errors.append((r['n'], r['word'], r['signs']))
            continue
        rd += 1
        if d == 0 and not r['doubtful'] and '[' not in r['word'] and r['status'] == 'read':
            io += 1
    return n, rd, io, errors


def main():
    k, c = _d.key(), _d.codes()
    T = [0, 0, 0]
    if '--control' in sys.argv:
        signs = sorted(k); vals = [k[s] for s in signs]; r = random.Random(1)
        best = 0
        for _ in range(200):
            r.shuffle(vals); kk = dict(zip(signs, vals))
            best = max(best, max(tally(x, kk, c, False)[1] - sum(1 for w in rows(x) if w['signs'].startswith('(') and w['status'] != 'not read') for x in LETTERS))
        print('shuffled key, 200 trials: at most', best, 'words (codes left out) in any letter')
        return
    for x in LETTERS:
        n, rd, io, err = tally(x, k, c)
        T = [T[0] + n, T[1] + rd, T[2] + io]
        print('%s  %d cipher words, read %d (%.3f), image-only %d (%.3f)%s' % (x, n, rd, rd / n, io, io / n, '  ERRORS %s' % err if err else ''))
    print('all  %d cipher words, read %d (%.3f), image-only %d' % (T[0], T[1], T[1] / T[0], T[2]))


if __name__ == '__main__':
    main()
