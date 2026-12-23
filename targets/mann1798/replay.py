"""Adapter for docs/_replay.py: key.tsv applied to ct/1798.txt, against reading/1798.md."""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'ct/', 'reading': 'reading/'}
POLYPHONY = {}


def mechanical():
    k = {r['sign']: r['letter'].lower() for r in csv.DictReader(open(H / 'key.tsv', encoding='utf-8'), delimiter='\t')}
    body = ''.join(l for l in open(H / 'ct' / '1798.txt', encoding='utf-8') if l[0] != '#')
    return [('1798', [[(t, k[t]) for t in w.split()] for w in re.findall(r'\{([^}]*)\}', body)])]


def reading():
    return {'1798': ' '.join(re.findall(r'‹([^›]*)›', (H / 'reading' / '1798.md').read_text(encoding='utf-8').split('-->')[-1]))}
