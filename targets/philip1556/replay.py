"""Key replay for philip1556 (docs/_replay.py): key_G.tsv applied to transcription.txt through alignment.tsv.
The reading is rebuilt from alignment.tsv: words counted as holes by scripts/count.py are written as a run of # as long as the key output (one unread word); inside
Lobo Cabrera's passage (basis lobo) a word the key does not spell is written in [ ] (read from his printed text)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
from decrypt import load_key

DIVIDED = True
SOURCES = {'key': 'key_G.tsv', 'transcription': 'transcription.txt', 'reading': 'alignment.tsv (reading.md)'}
_key = load_key(os.path.join(HERE, 'key_G.tsv'))
POLYPHONY = {s: [x for x in a.split(',') if x] for s, (v, a) in _key.items() if a}

def _rows():
    for l in open(os.path.join(HERE, 'alignment.tsv'), encoding='utf-8'):
        if l.startswith('#') or l.startswith('line\t') or not l.strip():
            continue
        yield l.rstrip('\n').split('\t')

def _val(s):
    v = _key[s][0]
    return None if v == '?' else ('' if v == 'NULL' else v)

def mechanical():
    words = []
    for line, signs, word, basis in _rows():
        if basis == 'null':
            continue
        words.append([(s, _val(s)) for s in signs.split()])
    return [('panel', words)]

def reading():
    out = []
    for line, signs, word, basis in _rows():
        if basis == 'null':
            continue
        vals = [_key[s][0] for s in signs.split()]
        spelled = all(v not in ('?',) for v in vals) and ''.join(v for v in vals if v != 'NULL').lower() == word.replace(' ', '').lower()
        if basis == 'unresolved' or (basis == 'key' and not spelled) or (basis == 'lobo' and ('?' in vals or '[' in word)):
            n = sum(1 if v in ('?',) else len(v) for v in vals if v != 'NULL')
            out.append('#' * max(1, n))
        elif basis == 'lobo' and not spelled:
            out.append('[' + word.replace(' ', '') + ']')
        else:
            out.append(word.replace(' ', ''))
    return {'panel': ' '.join(out)}
