"""Adapter for docs/_replay.py: each word table (<id>_words.tsv, made from the transcriptions) under key.tsv and codes.tsv, against the
cipher words of <id>_reading.md (the words between ⟦ and ⟧). The cipher marks no word division; the words are those of the tables.

A code is one unit; a code with no value is passed as an open unit. A word the count leaves unread (a writer's slip, or a sign whose
value makes no word) is passed as one open unit; the reading gives the sense in [ ]. A sign the copies left undecided is passed with
the value of its first shape, and the other shapes' values are declared in POLYPHONY; so are the look-alike shapes of count.LOOK."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
SOURCES = {'key': ['key.tsv', 'codes.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def _poly():
    k = _d.key()
    p = {}
    for x in _d.LETTERS:
        for r in _c.rows(x):
            for t in r['signs'].split():
                t = t.rstrip('*')
                if t.startswith('{'):
                    vals = [k[s] for s in t[1:-1].split('|') if s in k]
                    if len(vals) > 1:
                        p[t] = sorted(set(vals[1:]) - {vals[0]})
                elif t in _c.LOOK and t in k:
                    o = sorted({k[s] for s in _c.LOOK[t] if s in k} - {k[t]})
                    if o:
                        p[t] = o
    return {u: v for u, v in p.items() if v}


POLYPHONY = _poly()


def mechanical():
    k, c, out = _d.key(), _d.codes(), []
    for x in _d.LETTERS:
        line = []
        for r in _c.rows(x):
            if r['signs'].startswith('('):
                n = re.sub(r'\D', '', r['signs'])
                line.append([(r['signs'], c.get(n) if r['status'] != 'not read' else None)])
            elif r['status'] == 'not read':
                line.append([(r['signs'].replace(' ', '-'), None)])
            else:
                w = []
                for t in r['signs'].split():
                    tt = t.rstrip('*')
                    if tt.startswith('{'):
                        v = [k[s] for s in tt[1:-1].split('|') if s in k]
                        w.append((t, v[0] if v else None))
                    else:
                        w.append((t, k.get(tt)))
                line.append(w)
        out.append((x, line))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        text = open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8').read()
        out[x] = ' '.join(re.findall(r'⟦(.*?)⟧', text, re.S))
    if __name__ == '__main__':
        return out
    # for docs/_replay.py: a whole word in [ ] (not read; sense supplied) is a hole; punctuation dropped
    return {x: ' '.join('#' if (w.startswith('[') and w.endswith(']')) else w for w in words_of(t)) for x, t in out.items()}


def words_of(text):
    return re.findall(r'\{[^}]*\}|\[[^\]]*\]|(?:[\w\'’]|\[\w+\])+', text)


if __name__ == '__main__':
    # check: the words of each reading against the word table
    R = reading()
    for x in _d.LETTERS:
        a = words_of(R[x]); b = _c.rows(x)
        bad = []
        for i in range(max(len(a), len(b))):
            wa = a[i] if i < len(a) else None
            rb = b[i] if i < len(b) else None
            if rb is None or wa is None:
                bad.append((i + 1, wa, rb and rb['word'])); continue
            want = rb['word']
            if rb['status'] == 'not read':
                ok = wa.startswith('[') and wa.endswith(']')
            elif want.startswith('{'):
                ok = _c.fold(re.sub(r'\W', '', wa)) == _c.fold(re.sub(r'\W', '', want))
            else:
                ok = _c.fold(wa.replace('’', "'")) == _c.fold(want)
            if not ok:
                bad.append((i + 1, wa, want))
        print(x, len(a), 'reading words,', len(b), 'table words', 'OK' if not bad else bad[:8])
