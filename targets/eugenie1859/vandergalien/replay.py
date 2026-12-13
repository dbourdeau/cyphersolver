"""docs/_replay.py adapter for Napoleon III's draft of 2 August 1870 (AN 400AP/68), the only document in this
subfolder:

    python docs/_replay.py eugenie1859/vandergalien --check

It covers the eleven code groups of the 1870 draft only. George Lasry's and Jimmy Apples' 1859 readings in the parent
folder are not replayed here. The key is code E as published in the parent folder (lasry_key.csv, apples/key.tsv) plus
the seven values of key_1870_additions.tsv; the groups come from the transcription file. The clear words around the
coded clause ("Je saurai" ... "qu'il convient") are given as clear text, to anchor the alignment.
"""
import csv, io, os

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.dirname(HERE)

DIVIDED = False          # code groups do not mark word division
POLYPHONY = {}
SOURCES = {'key': '../lasry_key.csv, ../apples/key.tsv, key_1870_additions.tsv',
           'transcription': 'draft_1870-08-02_transcription.txt',
           'reading': '../texts/napoleon1870_0802_reading.md'}
LABEL = '2 Aug 1870'


def _text(path):
    with open(path, encoding='utf-8') as f:
        return f.read().replace('\r', '')


def _key():
    key = {}
    for r in csv.DictReader(io.StringIO(_text(os.path.join(TARGET, 'lasry_key.csv')))):
        if r['code'].strip().isdigit():
            key.setdefault(int(r['code']), r['value'].strip())
    for line in _text(os.path.join(TARGET, 'apples', 'key.tsv')).splitlines():
        p = line.split('\t')
        if line.strip() and not line.startswith('#') and p[0].strip().isdigit():
            key[int(p[0])] = p[1].strip()       # Apples writes accents (30 = à); Lasry's values are the same letters
    for line in _text(os.path.join(HERE, 'key_1870_additions.tsv')).splitlines():
        p = line.split('\t')
        if line.strip() and not line.startswith('#'):
            key.setdefault(int(p[0]), p[1])
    return key


def _groups():
    lines = _text(os.path.join(HERE, 'draft_1870-08-02_transcription.txt')).splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith('# The cipher alone'))
    return [int(x) for x in lines[i + 1].lstrip('# ').split()]


def mechanical():
    key = _key()
    clear_before = [[(None, 'je')], [(None, 'saurai')]]
    clear_after = [[(None, "qu'il")], [(None, 'convient')]]
    coded = [[(g, key.get(g))] for g in _groups()]
    return [(LABEL, clear_before + coded + clear_after)]


def reading():
    text = _text(os.path.join(TARGET, 'texts', 'napoleon1870_0802_reading.md'))
    body = text.split('## Reading', 1)[1]
    start = body.index('Je saurai')
    end = body.index('convient', start) + len('convient')
    return {LABEL: body[start:end].replace('**', '')}
