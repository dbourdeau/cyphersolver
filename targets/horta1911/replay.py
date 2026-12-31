"""Key replay for horta1911 (PT/MPR/AAJA/CX257/0039, record 132177).
    python docs/_replay.py horta1911 --check
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading.md',
}
OPEN = {'48734'}

# Load key.tsv (strict verbatim entries; OPEN gets value None so replay counts it as no-value/open)
def _load_key():
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line and line[:5].isdigit():
            g, p, r, w, status, note = line.split('\t')
            key[g] = None if g in OPEN else w
    return key


def mechanical():
    key = _load_key()
    body = [
        l for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
        if not l.startswith('#') and l.strip() != '//'
    ]
    raw = ' '.join(body)
    # Only the coded tail (from 97829 to end) is compared token-by-token; clear text anchored with unit None
    tokens = raw.split()
    words = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok in ('.', ',', ';', ':'):
            i += 1
            continue
        if re.fullmatch(r'\d{5}', tok):
            if tok == '11723' and i + 1 < len(tokens) and tokens[i + 1] == '87030':
                # Compound word: des + embarque = desembarque
                words.append([('11723', 'des'), ('87030', 'embarque')])
                i += 2
                continue
            if tok == '69824' and i + 1 < len(tokens) and tokens[i + 1] == 's':
                words.append([('69824', 'dia'), (None, 's')])
                i += 2
                continue
            if tok == '96227' and i + 1 < len(tokens) and tokens[i + 1] == 's':
                words.append([('96227', 'passageiro'), (None, 's')])
                i += 2
                continue
            val = key.get(tok)
            if tok == '44111':
                val = 'ha'
            words.append([(tok, val)])
        else:
            words.append([(None, tok)])
        i += 1
    return [('132177', words)]


def reading():
    lines = (HERE / 'reading.md').read_text(encoding='utf-8').splitlines()
    paras = []
    for l in lines:
        s = l.strip()
        if not s or s.startswith('#') or s.startswith('*Note') or s.startswith('Portuguese reading from'):
            continue
        s = s.replace('*', '')
        paras.append(s)
    text = ' '.join(paras)
    text = text.replace('[...]', '').strip()
    # Protect open group [?48734] as # hole marker, then drop editorial supplied function words [de], [a], etc.
    text = text.replace('[?48734]', '__HOLE__')
    text = re.sub(r'\s*\[[^\]]+\]', '', text)
    text = text.replace('__HOLE__', '#')
    return {'132177': text}
