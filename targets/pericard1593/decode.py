"""Apply key.tsv to the cipher runs of transcription.txt; write decryption.txt and validation.tsv (unedited output).
python targets/pericard1593/decode.py [--check]   (--check compares with the files and writes nothing)"""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent

def key():
    rows = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and not l.startswith(('#', 'sign\t'))]
    return {r[0]: (r[1], r[2], int(r[3])) for r in rows}

def norm(t):
    t = t.rstrip('?')
    if t == 'I': return t
    return t.lower().replace('byllon', 'billon')

def runs():
    t = ' '.join(l[3:] for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    return [[x for x in r.split() if x not in ('|', '.', '<del>')] for r in re.findall(r'\[([^\]]*)\]', t)]

def value(t, k):
    v, part, _ = k[norm(t)]
    return ' <%s> ' % v if part == 'name' else v

if __name__ == '__main__':
    k, R = key(), runs()
    out = ['# transcription.txt decoded with key.tsv by decode.py. Unedited. <..> = cover word for a name.']
    for i, r in enumerate(R, 1):
        out += ['run %d signs: %s' % (i, ' '.join(r)), 'run %d text : %s' % (i, ''.join(value(t, k) for t in r).strip())]
    dec = '\n'.join(out) + '\n'
    val = '# model: fr-1600-letters\n# source: transcription.txt with key.tsv\n' + ''.join(
        '%s\t%s\n' % (norm(t), '?' if k[norm(t)][1] == 'name' else k[norm(t)][0]) for r in R for t in r)
    bad = 0
    for n, t in (('decryption.txt', dec), ('validation.tsv', val)):
        if '--check' in sys.argv: bad += (H / n).read_text(encoding='utf-8') != t
        else: (H / n).write_text(t, encoding='utf-8', newline='\n')
    c = collections.Counter(norm(t) for r in R for t in r)
    wrong = {s: (c[s], k[s][2]) for s in k if c[s] != k[s][2]}
    print(dec + 'signs: %d, distinct: %d; letter signs: %d' % (sum(c.values()), len(c), sum(n for s, n in c.items() if k[s][1] == 'letter')))
    if wrong: print('use counts that differ from key.tsv (found, listed):', wrong)
    if '--check' in sys.argv: print('check:', 'DIFFERENT' if bad else 'same')
    sys.exit(bool(bad or wrong))
