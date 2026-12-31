"""Adapter for docs/_replay.py: key_danish_chancery_1655_1667.tsv applied to transcription.txt.

The reading below is the cipher portions of the German text in reading_en.md, line by line. A code the key does
not carry is a hole (#), whatever reading_en.md suggests for it from context. The crossed-out token on P06 is
left out, as in verify_replay.py.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key_danish_chancery_1655_1667.tsv', 'transcription': 'transcription.txt',
           'reading': 'cipher portions of reading_en.md (in replay.py)'}

# token count of each cipher word, per transcription line
WORDS = {'P01': [13, 1, 1], 'P02': [1, 3, 1], 'P03': [1], 'P04': [4], 'P05': [1],
         'P06': [1, 1, 1, 1, 2, 6], 'P07': [1], 'P08': [1, 1], 'P09': [1, 1, 1], 'P10': [9],
         'P11': [1, 6], 'P12': [1, 1, 2], 'P13': [1, 1, 1], 'P14': [1, 1, 1], 'P15': [9], 'P16': [1, 1, 1, 1]}

READING = {
    'P01': 'Versammeelung von Holland', 'P02': 'dass diese #', 'P03': 'Equipage', 'P04': 'dieser', 'P05': 'Staat',
    'P06': 'in des # und dero Reiche', 'P07': 'Ich', 'P08': 'mitt den', 'P09': 'Ambassadeur von Franckreich',
    'P10': 'Destradeu', 'P11': 'bey seiner', 'P12': '# des Koenigvonfranckreichs', 'P13': 'dass der KoenigvonDaenemark',
    'P14': 'von den Koenigvonfranckreich', 'P15': 'assistirt', 'P16': 'bey den Koenigvonfranckreich EKM',
}


def _rows(name):
    with open(os.path.join(HERE, name), encoding='utf8') as f:
        return [l.rstrip('\n') for l in f if l.strip() and not l.startswith('#')]


def mechanical():
    key = dict(l.split('\t', 1) for l in _rows(SOURCES['key']))
    out = []
    for line in _rows(SOURCES['transcription']):
        label, body = line.split(':', 1)
        toks = [t for t in body.split() if t != '?']
        assert len(toks) == sum(WORDS[label]), label
        words, i = [], 0
        for n in WORDS[label]:
            words.append([(t, key.get(t)) for t in toks[i:i + n]])
            i += n
        out.append((label, words))
    return out


def reading():
    return dict(READING)
