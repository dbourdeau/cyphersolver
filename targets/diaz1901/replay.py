"""Feeds docs/_replay.py: key.tsv on transcription.txt against reading.md."""
import os, re
D = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
def _key():
    return dict(l.split('\t')[:2] for l in open(D + '/key.tsv', encoding='utf-8').read().strip().split('\n')[1:])
def mechanical():
    K = _key(); words = []
    for line in open(D + '/transcription.txt', encoding='utf-8'):
        if not line.startswith('L'): continue
        for clear, code in re.findall(r'\[([^\]]+)\]|(\d+)', line[4:]):
            words.append([(None, clear)] if clear else [(code, K.get(code))])
    return [('telegram', words)]
def reading():
    t = open(D + '/reading.md', encoding='utf-8').read().split('ours.')[1].split('Porfirio')[0]
    for a, b in (('{parada}', 'par[a]da'), ('{este}', 'est[e]'), ('{por}', '[p]or')): t = t.replace(a, b)
    return {'telegram': re.sub('[⟦⟧]', '', t).strip()}
