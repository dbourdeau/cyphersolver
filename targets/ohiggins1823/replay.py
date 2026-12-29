"""Key replay adapter for targets/ohiggins1823 (docs/_replay.py)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}


def load_key():
    key = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            key[parts[0]] = parts[1]
    return key


def mechanical():
    key = load_key()
    p1 = ['38', '48', '36']
    p2 = ['54', '24', '16', '38', '24', '56']
    p3 = [
        '50', '48', '54', '42', '32', '58', '16', '22', '66', '38', '16', '48',
        '58', '54', '16', '38', '16', '58', '48', '42', '16', '54', '24',
        '50', '16', '54', '16', '42', '32', '62', '32', '16', '28', '24',
    ]
    return [
        ('P1', [[(c, key[c]) for c in p1]]),
        ('P2', [[(c, key[c]) for c in p2]]),
        ('P3', [[(c, key[c]) for c in p3]]),
    ]


def reading():
    return {
        'P1': 'lo[s]',
        'P2': 'reales',
        'P3': 'por mitad y la otra la tomaré para mi viage',
    }
