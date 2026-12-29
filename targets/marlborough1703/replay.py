"""Key replay adapter for targets/marlborough1703 (docs/_replay.py)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

DIVIDED = True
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
    passages = [
        ('P1', ['15', '24', '38', '26', '36', '23']),
        ('P2', ['10', '35', '39', '24', '23', '15', '37', '39', '14']),
        ('P3', ['25', '32', '36', '26', '31', '36', '32', '36', '26', '24']),
        ('P4', ['37', '39', '35', '36', '36']),
    ]
    out = []
    for label, codes in passages:
        word = [(c, key.get(c)) for c in codes]
        out.append((label, [word]))
    return out


def reading():
    return {
        'P1': 'Stepney',
        'P2': 'Wratislau',
        'P3': 'commendement',
        'P4': "l'ar[m]ée",
    }
