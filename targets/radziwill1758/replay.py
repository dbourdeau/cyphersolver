"""Adapter for docs/_replay.py: the transcriptions under key.tsv against the cipher parts (between ⟦ ⟧) of A_reading.md and
B_reading.md. The cipher marks word division (spaces), so words are the groups of the *_words.tsv files, as in count.py.
Punctuation numbers (830-850) and nulls are left out. j is read as i."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import decode
sys.path.remove(HERE)
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['A_transcription.txt', 'B_transcription.txt'], 'reading': ['A_reading.md', 'B_reading.md']}
def _rows(x):
    with open(os.path.join(HERE, x + '_words.tsv'), encoding='utf-8') as f:
        return [r for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t')]
def mechanical():
    K = decode.key(); out = []
    for x in 'AB':
        ws = []
        for r in _rows(x):
            g = r['groups']
            if g.isdigit():
                ws.append([(g, K.get(g))])
            else:
                ws.append([(c, K.get('i' if c == 'j' else c)) for c in g if c != '='])
        out.append((x, ws))
    return out
def reading():
    out = {}
    for x in 'AB':
        with open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8') as f:
            body = '\n'.join(l for l in f.read().splitlines() if not l.startswith('#'))
        out[x] = ' '.join(re.findall('⟦(.*?)⟧', body))
    return out
