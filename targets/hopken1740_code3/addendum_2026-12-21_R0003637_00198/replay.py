"""Replay script for docs/_replay.py against ../key.tsv (targets/hopken1740_code3/key.tsv)."""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
KEY_FILE = HERE.parent / 'key.tsv'

DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': '../key.tsv',
    'transcription': 'transcription.txt',
    'reading': 'reading_aligned.txt',
}

def _load_key():
    k = {}
    for line in KEY_FILE.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        parts = line.split('\t')
        if len(parts) >= 2 and re.match(r'^\d{4}$', parts[0]):
            k[parts[0]] = parts[1]
    return k

def mechanical():
    key = _load_key()
    units = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        body = line.split(':', 1)[1] if ':' in line else line
        for g in re.findall(r'\b\d{4}\b', body):
            units.append((g, key.get(g)))
    return [('cipher', [units])]

def reading():
    return {'cipher': (HERE / 'reading_aligned.txt').read_text(encoding='utf-8').strip()}
