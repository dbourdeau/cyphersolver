"""Decode the two Carlos Roca letters with ../key.tsv and key_additions.tsv, and count the words. Standard library only.
    python decode.py            write decryption_letter1.txt and decryption_letter2.txt, print the counts
    python decode.py --check    compare with the files
    python decode.py --test     ../key.tsv alone, letter 2, against the clear copy of the time and 200 shuffled keys
A word is sure when every sign in it has a value of grade C or M in ../key.tsv or grade C or S in key_additions.tsv, and it is not in HOLE
(letters missing, or no word). A word with a sign of grade I or D, or with no value, is a hole."""
import difflib, pathlib, random, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
HOLE = {1: {'ela', 'o', 'combre', 'e', 'ordendo', 'mu', 'asegara', 'hbga', 'binicore', 'si', 'poaran', 'segaros', 'epoesb'},
        2: {'pi', 's', 'breencia', 'hd', 'gleria', 'hdenre', 'nuos', 'icuenta', 'conferme', 'para_que', 'po', 'e', 'ndose', 'gurar', 'pa'}}


def rows(f): return [l.split('\t') for l in f.read_text(encoding='utf-8').splitlines()[0:] if l and not l.startswith('#')]


BASE = {r[0]: (r[1].replace(' ', '_'), r[2]) for r in rows(H.parent / 'key.tsv') if r[0] != 'group'}
ADD = {r[0]: (r[1], r[2]) for r in rows(H / 'key_additions.tsv') if r[0] != 'sign'}


def value(t, K):
    if t in K: v = K[t]
    elif t.endswith('_') or t in ('20~', '30~'): return '', 'C'          # underlined or looped = null (../contributor_dudout_bne8695)
    else:
        b = t.rstrip('?')
        b = b if b in K else b.rstrip(':')
        b = b if b in K or b[:1] != 'J' else 'j' + b[1:]
        if b not in K or t in ('G:', 'G?'): return f'[{t}]', 'open'
        v = K[b]
    return ('', v[1]) if 'nula' in v[0] else v


def cipher(n): return [l.split(' ', 1) for l in (H / f'transcription_letter{n}.txt').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def decode(n, K): return [(a, [value(t, K) for t in ct.split()]) for a, ct in cipher(n)]


def words(n, lines):
    W = dict(rows(H / f'words_letter{n}.txt')); out, cur, ok = [], '', True
    for a, vs in lines:
        ch = [(c, g in ('C', 'M', 'S')) for v, g in vs for c in ([v] if v.startswith('[') else v)]
        s = W[a]; run = s.endswith('-'); s = s[:-1] if run else s; i = j = 0
        while j < len(s):
            if s[j] == ' ': out.append((a, cur, ok)); cur, ok, j = '', True, j + 1; continue
            c, g = ch[i]
            if s[j:j + len(c)] != c: sys.exit(f'letter {n}, {a}: "{s[j:]}" does not follow the key at {c!r}')
            cur += c; ok &= g; i += 1; j += len(c)
        if i != len(ch): sys.exit(f'letter {n}, {a}: signs left over')
        if not run: out.append((a, cur, ok)); cur, ok = '', True
    return out


def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if c.isalpha() and c.isascii())
    return t.replace('v', 'u').replace('y', 'i').replace('j', 'i').replace('z', 'c')


if '--test' in sys.argv:
    clear = norm(re.sub(r'\[[^]]*\]', '', re.sub(r'(?m)^#.*$', '', (H / 'period_copy_letter2.txt').read_text(encoding='utf-8'))))
    def score(K):
        d = norm(''.join(v for _, vs in decode(2, K) for v, g in vs if g != 'open'))
        return sum(b.size for b in difflib.SequenceMatcher(None, clear, d, autojunk=False).get_matching_blocks()) / len(clear)
    real = score(BASE); random.seed(39); ks = list(BASE); best = 0
    for _ in range(200):
        vs = list(BASE.values()); random.shuffle(vs); best = max(best, score(dict(zip(ks, vs))))
    print(f'../key.tsv alone: {real:.3f} of the letters of the clear copy in order; best of 200 shuffled keys {best:.3f}'); sys.exit()
for n in (1, 2):
    L = decode(n, {**BASE, **ADD}); f = H / f'decryption_letter{n}.txt'
    t = '# Output of ../key.tsv with key_additions.tsv, not corrected. [ ] a sign with no value, · a null.\n' + ''.join(a + '\t' + ' '.join(v or '·' for v, _ in vs) + '\n' for a, vs in L)
    if '--check' in sys.argv: print('same' if f.read_text(encoding='utf-8') == t else 'DIFFERS', end=' | ')
    else: f.write_text(t, encoding='utf-8', newline='\n')
    w = words(n, L); good = [x for x in w if x[2] and x[1] not in HOLE[n] and x[:2] != ('v06', 'os')]
    print(f'letter {n}: {sum(len(v) for _, v in L)} groups, {sum(g == "open" for _, v in L for _, g in v)} without a value; {len(good)} of {len(w)} words sure ({len(good) / len(w):.3f})')
    if '-v' in sys.argv: print('   holes:', ', '.join(f'{a} {x}' for a, x, k in w if (a, x, k) not in good))
