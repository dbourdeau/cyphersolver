"""Adapter for docs/_replay.py: key.txt applied to ct_003.txt, ct_004.txt and ct_006.txt (decode.py's rule), against
reading_004.md and reading_003_006.md, each letter as one run.

The decode rule is decode.py's: pair a,b is letter b of line a of key.txt, letters only; a cell outside a row is
an open code. [X] in a transcription (an ink blot or deletion covering one or more pairs) is a hole on both sides;
'?' after a pair (doubtful reading) is still looked up; the writer's divider '|' is ignored. Clear text ({...} in
the transcriptions, *italics* in the readings) is left out on both sides: the readings carry clear German that the
transcriptions shorten to '...'. In the readings ⟨x⟩ is the editor's mark for a writer's slip (the key gives a
neighbouring cell's letter) and is taken as a marked emendation [x]; [x] is a letter the writer left out (marked);
[X], [X: ...] and [blot] are holes. Word division is marked only now and then, so words are counted over the
reading. Covered: all three cipher letters (the published readings).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.txt', 'transcription': 'ct_003.txt, ct_004.txt, ct_006.txt',
           'reading': 'reading_004.md, reading_003_006.md'}
DOCS = (('L003', 'ct_003.txt'), ('L004', 'ct_004.txt'), ('L006', 'ct_006.txt'))


def _key():
    K = {}
    for l in open(os.path.join(HERE, 'key.txt'), encoding='utf8'):
        if l.startswith('#') or not l.strip():
            continue
        n, txt = l.split(' ', 1)
        K[int(n)] = re.sub(r'[^a-z?]', '', txt.lower())
    return K


def mechanical():
    K, out = _key(), []
    for label, fn in DOCS:
        word = []
        for line in open(os.path.join(HERE, fn), encoding='utf8'):
            if line.startswith('#') or not line.strip():
                continue
            body = line.split(None, 1)[1] if len(line.split(None, 1)) > 1 else ''
            body = re.sub(r'\{[^}]*\}', ' ', body)
            for m in re.finditer(r'\[X\]|(\d+),(\d+)\??', body):
                if m.group(0) == '[X]':
                    word.append(('[X]', None))
                else:
                    a, b = int(m.group(1)), int(m.group(2))
                    row = K.get(a, '')
                    v = row[b - 1] if 0 < b <= len(row) and row[b - 1] != '?' else None
                    word.append(('%d,%d' % (a, b), v))
        out.append((label, [word]))
    return out


def _clean(s):
    s = '\n'.join(l for l in s.splitlines() if not l.startswith('#'))
    s = re.sub(r'\*[^*]*\*', ' ', s)                      # clear text
    s = re.sub(r'\[X[^\]]*\]|\[blot\]', '#', s)           # blots and deletions: holes
    s = s.replace('⟨', '[').replace('⟩', ']')             # writer's slips, marked by the reading
    return ' '.join(s.split())


def reading():
    t4 = open(os.path.join(HERE, 'reading_004.md'), encoding='utf8').read()
    t4 = t4[t4.index('## Reading'):t4.index('Clear text from')]
    t = open(os.path.join(HERE, 'reading_003_006.md'), encoding='utf8').read()
    n1 = t[t.index('## No. 1'):]
    n1 = n1[:n1.index('\n"')]
    n2 = t[t.index('## No. 2'):]
    n2 = n2[:n2.index('\nThe "Schreiben"')]
    return {'L003': _clean(n1), 'L004': _clean(t4), 'L006': _clean(n2)}
