"""Apply Nevers key no. 40 (key.tsv) to the cipher runs of the two letters and write decryption_*.txt (unedited output).
Runs from any directory: python targets/brulart1593/decode.py [--check]"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
LETTERS = {'letter', 'null'}

def key(path='key.tsv'):
    k = {}
    for l in (H / path).read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l.strip() or l.startswith('sign\t'): continue
        s, v, part = l.split('\t')[:3]
        k.setdefault(s, []).append((v, part))
    return k

def runs(path):
    t = ' '.join(l[3:] for l in (H / path).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    return [[x for x in r.split() if x != '/'] for r in re.findall(r'\{([^}]*)\}', t)]

def value(tok, k):
    s = tok.rstrip('?')
    if s not in k: return '[%s]' % tok
    v = '|'.join(x for x, _ in k[s])
    if k[s][0][1] == 'null': v = '-'
    elif k[s][0][1] != 'letter': v = '<%s>' % v
    return v + ('?' if tok.endswith('?') else '')

def text(name, k):
    out = [f'# transcription_{name}.txt decoded with key.tsv by decode.py. Unedited. <..> = word sign, - = null, ? = doubtful sign.']
    for i, r in enumerate(runs(f'transcription_{name}.txt'), 1):
        out += [f'run {i} signs : ' + ' '.join(r), f'run {i} values: ' + ' '.join(value(t, k) for t in r),
                f'run {i} text  : ' + ''.join(value(t, k) if len(value(t, k)) == 1 else ' %s ' % value(t, k) for t in r).replace('-', '').strip()]
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    k, bad = key(), 0
    for n in ('f198', 'f196'):
        p, t = H / f'decryption_{n}.txt', text(n, k)
        if '--check' in sys.argv: bad += p.read_text(encoding='utf-8') != t
        else: p.write_text(t, encoding='utf-8', newline='\n')
        print(t)
    pairs = [(t.rstrip('?'), value(t, k).strip('<>?')) for n in ('f198', 'f196') for r in runs(f'transcription_{n}.txt') for t in r]
    v = '# model: fr-1600-letters\n# source: transcription_f198.txt, transcription_f196.txt with key.tsv\n' + ''.join('%s\t%s\n' % (a, re.sub(r'[^A-Za-z-]', '', b.split('(')[0]) if b != '-' else '-') for a, b in pairs)
    p = H / 'validation.tsv'
    if '--check' in sys.argv: bad += p.read_text(encoding='utf-8') != v; print('check:', 'DIFFERENT' if bad else 'same')
    else: p.write_text(v, encoding='utf-8', newline='\n')
    print('signs:', len(pairs), 'distinct:', len({a for a, _ in pairs}))
    sys.exit(bool(bad))
