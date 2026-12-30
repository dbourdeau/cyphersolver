"""Replay for docs/_replay.py: johansson/key.tsv over the four letters, against johansson/reading_*.txt."""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent / 'johansson'
DIVIDED = False
POLYPHONY = {}
TEXTS = ('f151', 'f24', 'f54', 'f85')
SOURCES = {'key': 'johansson/key.tsv', 'transcription': 'johansson/transcription_*.tsv', 'reading': 'johansson/reading_*.txt'}


def rows(name):
    with (HERE / name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def mechanical():
    key = rows('key.tsv')
    out = []
    for t in TEXTS:
        k = {r['sign']: r['value_' + t].replace(' ', '') for r in key}
        signs = [s for r in rows(f'transcription_{t}.tsv') for s in r['signs'].split()]
        out.append((t, [[(s, None if k.get(s, '[?]') in ('[?]', '') or s == '[BLOT]' else k[s]) for s in signs if k.get(s) != '[NULL]']]))
    return out


def reading():
    out = {}
    for t in TEXTS:
        s = (HERE / f'reading_{t}.txt').read_text(encoding='utf-8')
        if '[Cipher' in s:
            s = s.split('[Cipher', 1)[1].split(']', 1)[1].split('[Clear')[0]
        else:
            s = s.split('\n\n', 1)[1]
        s = re.sub(r"\[(Boucau de Bayonne|120|i|François, duc d'Anjou|\? = le Pin|\.\.\.)\]", ' ', s)
        s = s.replace('{', '[').replace('}', ']')
        s = re.sub(r'\[\[(\w+)\](\w+)\]', r'[\1\2]', s)
        # a word with a supplied letter counts as marked as a whole
        out[t] = ' '.join('[' + re.sub(r'[\[\]]', '', w) + ']' if '[' in w and re.search(r'[A-Za-z]', w) else w for w in s.split())
    return out
