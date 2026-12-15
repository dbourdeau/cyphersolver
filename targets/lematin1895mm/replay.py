"""Key replay for Le Matin, 13 and 19 January 1895, 'M. M.' / 'M.' notices (catalogues 9646, 9647).

Adapter for docs/_replay.py: applies key.tsv mechanically to transcription.txt and compares
against reading.md's quoted French text. Clear headings (M. M., M.) and numerals are passed through.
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
    docs = {}
    cur = None
    for line in _read('transcription.txt').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        m = re.match(r'^\[(\d{4}-\d{2}-\d{2})\]$', s)
        if m:
            cur = m.group(1)
            docs[cur] = []
        elif cur:
            docs[cur].append(s)

    out = []
    for doc_id, lines in docs.items():
        text = ' '.join(lines)
        words = []
        if text.startswith('M. M. '):
            words.append([(None, 'M')])
            words.append([(None, 'M')])
            body = text[6:]
        elif text.startswith('M. '):
            words.append([(None, 'M')])
            body = text[3:]
        else:
            body = text
        for tok in re.findall(r"[A-Za-z]+|\d+", body):
            if tok.isalpha():
                words.append([(c.lower(), key.get(c.lower(), '?')) for c in tok])
            else:
                words.append([(None, tok)])
        out.append((doc_id, words))
    return out


def reading():
    res = {}
    cur = None
    for line in _read('reading.md').splitlines():
        m = re.match(r'^##\s+(\d+)\s+January\s+1895', line)
        if m:
            day = int(m.group(1))
            cur = f'1895-01-{day:02d}'
            res[cur] = []
        elif cur and line.startswith('>'):
            q = line[1:].strip()
            # Keep bracketed repairs inline as plain text for replay comparison
            res[cur].append(q)
    return {k: ' '.join(v) for k, v in res.items()}
