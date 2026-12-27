"""Apply Nevers key no. 41 (key.tsv) to the cipher runs of the three letters. Writes decryption_*.txt (unedited output),
validation.tsv and comparison_gloss.tsv (decode against the gloss of the time, word by word, from units.tsv).
python targets/gondi1593key41/decode.py [--check]"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
DOCS = ('f178', 'f189', 'f79')

def rows(name):
    L = [l for l in (H / name).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
    return [l.split('\t') for l in L[1:]]

def key():
    return {r[0]: (r[1], r[2]) for r in rows('key.tsv')}

def runs(doc):
    t = ' '.join(re.sub(r'^\d\d (\[margin[^\]]*\] )?', '', l) for l in (H / f'transcription_{doc}.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    return [[x for x in r.split() if x != '/'] for r in re.findall(r'\{([^}]*)\}', t)]

def value(tok, k):
    s = tok.rstrip('?')
    if s not in k: return '[%s]' % s
    v, part = k[s]
    v = '-' if part == 'null' else v if part == 'letter' else '<%s>' % v
    return v + ('?' if tok.endswith('?') else '')

def plain(toks, k):
    return ''.join(value(t, k).strip('?') for t in toks).replace('-', '')

def norm(w):
    w = re.sub(r'[<>\'() ]', '', w).lower()
    return w.replace('v', 'u').replace('j', 'i').replace('y', 'i')

def text(doc, k):
    o = [f'# transcription_{doc}.txt decoded with key.tsv by decode.py. Unedited. <..> = word sign, - = null, ? = doubtful sign, [n] = not on the key sheet.']
    for i, r in enumerate(runs(doc), 1):
        o += [f'run {i} signs : ' + ' '.join(r), f'run {i} values: ' + ' '.join(value(t, k) for t in r)]
    o += ['words        : ' + ' '.join(plain(u[1].split(), k) + ('?' if '?' in u[1] else '') for u in rows('units.tsv') if u[0] == doc)]
    return '\n'.join(o) + '\n'

if __name__ == '__main__':
    k, bad, U = key(), 0, rows('units.tsv')
    def out(name, t):
        global bad
        p = H / name
        if '--check' in sys.argv: bad += (not p.exists()) or p.read_text(encoding='utf-8') != t
        else: p.write_text(t, encoding='utf-8', newline='\n')
    for d in DOCS:
        a, b = [t for r in runs(d) for t in r], [t for u in U if u[0] == d for t in u[1].split()]
        assert a == b, (d, next((i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y) if a[:len(b)] != b[:len(a)] else (len(a), len(b)))
        out(f'decryption_{d}.txt', text(d, k))
    toks = [t for d in DOCS for r in runs(d) for t in r]
    out('validation.tsv', '# model: fr-1600-letters\n# source: transcription_*.txt with key.tsv\n' + ''.join('%s\t%s\n' % (t.rstrip('?'), '-' if value(t, k).startswith('-') else '?' if value(t, k)[0] == '[' else re.sub(r'[^A-Za-z]', '', k[t.rstrip('?')][0]).lower()) for t in toks))
    c = ['doc\tsigns\tdecoded\tgloss\tresult']; n = {}
    for d, s, g in U:
        p = plain(s.split(), k); r = 'no gloss' if g == '(none)' else 'same' if norm(p) == norm(g) else 'differs'
        n[d, r] = n.get((d, r), 0) + 1; c.append('\t'.join((d, s, p, g, r)))
    out('comparison_gloss.tsv', '\n'.join(c) + '\n')
    for d in DOCS:
        t = [t for r in runs(d) for t in r]
        print(d, 'signs', len(t), 'distinct', len(set(x.rstrip('?') for x in t)), 'not on sheet', [x for x in t if x.rstrip('?') not in k], {r: v for (e, r), v in n.items() if e == d})
    print('all signs', len(toks), 'distinct', len(set(x.rstrip('?') for x in toks)))
    print('\n'.join(l for l in c if l.endswith('differs')))
    if '--check' in sys.argv: print('check:', 'DIFFERENT' if bad else 'same')
    sys.exit(bool(bad))
