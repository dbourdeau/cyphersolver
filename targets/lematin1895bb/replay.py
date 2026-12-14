"""Key replay for Le Matin, ten personal notices in the B. B. Caesar-15 cipher (catalogues 9648-9657).

Adapter for docs/_replay.py: applies key.tsv (Caesar shift -15) mechanically to the **...** cipher
words of transcription.txt and compares against reading.md's quoted French text.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def _read(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def _load_key():
    k = {}
    for line in _read('key.tsv').splitlines()[1:]:
        if line.strip() and not line.startswith('#'):
            c, p = line.split('\t')
            k[c.strip().lower()] = p.strip().lower()
    return k


def mechanical():
    key = _load_key()
    out = []
    cur = None
    for line in _read('transcription.txt').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        m = re.match(r'^\[(\d{4}-\d{2}-\d{2})\]', s)
        if m:
            cur = m.group(1)
            continue
        words = []
        pos = 0
        for cm in re.finditer(r'\*\*([A-Za-z]+)\*\*', s):
            clear_before = s[pos:cm.start()]
            for w in re.findall(r"[^\W\d_]+", clear_before):
                words.append([(None, w)])
            cw = cm.group(1)
            words.append([(c.lower(), key[c.lower()]) for c in cw])
            pos = cm.end()
        for w in re.findall(r"[^\W\d_]+", s[pos:]):
            words.append([(None, w)])
        out.append((cur, words))
    return out


MONTHS = {
    'March': 3, 'May': 5, 'June': 6, 'July': 7, 'August': 8,
}


def reading():
    res = {}
    cur = None
    for line in _read('reading.md').splitlines():
        m = re.match(r'^##\s+(\d+)\s+([A-Za-z]+)\s+1895', line)
        if m:
            day, mon = int(m.group(1)), MONTHS[m.group(2)]
            cur = f'1895-{mon:02d}-{day:02d}'
            res[cur] = []
        elif cur and line.startswith('>'):
            q = line[1:].strip().replace('**', '')
            res[cur].append(q)
    return {k: ' '.join(v) for k, v in res.items()}
