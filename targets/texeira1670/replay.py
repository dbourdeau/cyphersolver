"""Adapter for docs/_replay.py: key.tsv applied to transcription_checked.txt, against the running reading reading_sv.md."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_checked.txt', 'reading': 'reading_sv.md'}


def mechanical():
    key = dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l[:1].isdigit())
    words = []
    for l in (HERE / 'transcription_checked.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#'):
            continue
        for chain in l.split(': ', 1)[1].split(', '):
            d = chain.replace('.', '')
            words.append([(d[i:i + 2], key.get(d[i:i + 2])) for i in range(0, len(d), 2)])
    return [('letter', words)]


def reading():
    t = (HERE / 'reading_sv.md').read_text(encoding='utf-8')
    return {'letter': re.search(r'## The cipher part.*?\n\n(.*?)\n\n## ', t, re.S).group(1)}
