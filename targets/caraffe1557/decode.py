"""Apply key.tsv to the cipher runs of transcription.txt, unedited; compare with the words of words.txt.
Writes decryption.txt, words.tsv and validation.tsv. python targets/caraffe1557/decode.py [--check] (--check writes nothing)
A word is "sure" only if no sign in it is doubtful (?) and the decoded letters are exactly the word."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
read = lambda n: [l for l in (H / n).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
norm = lambda s: re.sub('[^a-z]', '', s.lower()).replace('v', 'u').replace('j', 'i').replace('y', 'i')

def key():
    r = [l.split('\t') for l in read('key.tsv')][1:]
    return {x[0]: dict(value=x[1], part=x[2], letters=x[4]) for x in r}

def runs():
    return [r.split() for r in re.findall(r'\{([^}]*)\}', ' '.join(l.split(' ', 1)[1] for l in read('transcription.txt')))]

def words():
    R, W = runs(), [l.split()[1:] for l in read('words.txt')]
    assert len(R) == len(W), (len(R), len(W))
    for i, (r, w) in enumerate(zip(R, W), 1):
        assert sum(int(x.split(':')[0]) for x in w) == len(r), ('run', i, len(r))
        p = 0
        for x in w:
            n, t = x.split(':', 1)
            yield i, t, r[p:p + int(n)]
            p += int(n)

def main():
    K = key()
    val = lambda t: K[t.rstrip('?')]
    out = ['# transcription.txt decoded with key.tsv by decode.py. Unedited. <..> = cover word, - = null, ? = doubtful or unread sign.']
    vt = ['# model: fr-1600-letters', '# source: transcription.txt with key.tsv']
    for i, r in enumerate(runs(), 1):
        v = [('<%s>' % val(t)['value'] if val(t)['part'] in ('word', 'name') else val(t)['value'].split('/')[0]) + ('?' if t[-1] == '?' and val(t)['part'] != 'unread' else '') for t in r]
        out += ['run %d signs : %s' % (i, ' '.join(r)), 'run %d values: %s' % (i, ' '.join(v))]
        vt += ['%s\t%s' % (t.rstrip('?'), {'null': '-', 'unread': '?', 'name': '?'}.get(val(t)['part'], val(t)['letters'])) for t in r]
    rows, sure, total = ['run\tword\tsigns\tdecoded\tstate'], 0, 0
    for i, w, s in words():
        d = ''.join(val(t)['letters'] for t in s)
        ok = (w in s and val(w)['part'] == 'name') or (d == norm(w) and not any(t[-1] == '?' for t in s) and w != '?')
        sure += ok; total += 1
        rows.append('\t'.join([str(i), w, ' '.join(s), d or '-', 'sure' if ok else 'not sure']))
    bad = 0
    for n, t in (('decryption.txt', out), ('validation.tsv', vt), ('words.tsv', rows)):
        t = '\n'.join(t) + '\n'
        if '--check' in sys.argv: bad += (H / n).read_text(encoding='utf-8') != t
        else: (H / n).write_text(t, encoding='utf-8', newline='\n')
    S = [t.rstrip('?') for r in runs() for t in r]
    print('signs %d, distinct %d; words %d, sure %d (%.3f)' % (len(S), len(set(S)), total, sure, sure / total))
    print('not sure:', '; '.join(x.replace('\t', ' | ') for x in rows[1:] if x.endswith('not sure')))
    print('in key, not in text:', sorted(set(K) - set(S)))
    if '--check' in sys.argv: print('check:', 'DIFFERENT' if bad else 'same')
    return bad
if __name__ == '__main__': sys.exit(bool(main()))
