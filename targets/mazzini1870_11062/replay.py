import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'decryption.txt',
}

ROM = {'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7,'VIII':8,'IX':9,'X':10}

def _load_key():
    k = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('cipher'):
                continue
            parts = line.split('\t')
            if len(parts) >= 2:
                k[parts[0]] = parts[1]
    return k

def mechanical():
    k = _load_key()
    words = []
    cur_line = None
    with open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('['):
                continue
            gid, rest = line.split(None, 1)
            rest = re.sub(r',?\s*etc\.?$', '', rest).strip()
            tokens = [t for t in re.split(r'[.\s]+', rest) if t]
            word_units = []
            for t in tokens:
                if t in ROM:
                    cur_line = ROM[t]
                elif t.isdigit():
                    unit = f'B.{cur_line}.{int(t)}'
                    word_units.append((unit, k.get(unit)))
            words.append(word_units)
    return [('11062', words)]

def reading():
    out = []
    with open(os.path.join(HERE, 'decryption.txt'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or line.startswith('['):
                continue
            gid, word = line.split(None, 1)
            out.append(word)
    return {'11062': ' '.join(out)}
