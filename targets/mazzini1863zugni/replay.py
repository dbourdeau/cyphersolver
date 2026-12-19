import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'decryption.txt',
}

ROM = {
    'I':1,'II':2,'III':3,'IV':4,'V':5,'VI':6,'VII':7,'VIII':8,'IX':9,'X':10,
    'XI':11,'XII':12,'XIII':13,'XIV':14,'XV':15,'XVI':16,'XVII':17,'XVIII':18,'XIX':19,'XX':20
}

def _load_key():
    k = {}
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('line') or line.startswith('cipher'):
                continue
            parts = line.split('\t')
            if len(parts) >= 3 and parts[0].isdigit() and parts[1].isdigit():
                k[f'R.{int(parts[0])}.{int(parts[1])}'] = parts[2].lower()
            elif len(parts) >= 2:
                k[parts[0]] = parts[1].lower()
    return k

def mechanical():
    k = _load_key()
    by_doc = {}
    cur_line = None
    with open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            gid, rest = line.split('\t', 1)
            doc = gid.split('_')[0]
            tokens = [t for t in re.split(r'[.\s]+', rest) if t]
            word_units = []
            for t in tokens:
                if t in ROM:
                    cur_line = ROM[t]
                elif t.isdigit():
                    unit = f'R.{cur_line}.{int(t)}'
                    word_units.append((unit, k.get(unit)))
            by_doc.setdefault(doc, []).append(word_units)
    return list(by_doc.items())

def reading():
    by_doc = {}
    with open(os.path.join(HERE, 'decryption.txt'), encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split('\t')
            if len(parts) >= 3:
                doc = parts[0].split('_')[0]
                by_doc.setdefault(doc, []).append(parts[2].strip())
    return {doc: ' '.join(ws) for doc, ws in by_doc.items()}
